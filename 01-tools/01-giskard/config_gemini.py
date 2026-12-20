"""
Gemini configuration helpers for Giskard v3.

By default these helpers use the **Gemini Developer API** with a free API key
from Google AI Studio (https://aistudio.google.com/apikey). No Google Cloud
project, billing account or ``gcloud`` login is needed.

Vertex AI is still supported as an optional backend: set
``GEMINI_BACKEND=vertexai`` and ``GCP_PROJECT_ID`` (with Application Default
Credentials) to route the same calls through your Google Cloud project.

How it fits together in Giskard v3:

* The system under test is a plain (sync or async) Python function,
  ``str -> str`` for a single-turn chatbot.
* Giskard's own LLM calls (scenario generation and LLM-as-judge checks) go
  through a *default generator*, set with ``set_default_generator()`` or the
  ``GISKARD_CHECKS_DEFAULT_MODEL`` environment variable, using a
  ``provider/model`` string such as ``google/gemini-3.8-flash``.
* The ``google/`` provider uses the ``google-genai`` SDK and reads
  ``GEMINI_API_KEY`` (or ``GOOGLE_API_KEY``) from the environment.

Usage:
    export GEMINI_API_KEY="your-api-key"

    from config_gemini import configure_giskard, get_genai_client

    config = configure_giskard()      # Giskard judges/generators -> Gemini
    client = get_genai_client(config) # google-genai client for your own app

Requirements (Python 3.12+):
    pip install "giskard[scan,google]" google-genai
"""

import os
from dataclasses import dataclass
from typing import Optional

# Gemini 2.0 Flash and the vertexai.generative_models SDK module were shut
# down in June 2026. Override these with environment variables if you want
# to use different models.
DEFAULT_MODEL = "gemini-3.8-flash"
DEFAULT_EMBEDDING_MODEL = "gemini-embedding-001"

API_KEY_HELP = (
    "Set a Gemini API key with: export GEMINI_API_KEY='your-api-key'\n"
    "Get a free key at https://aistudio.google.com/apikey (no GCP project needed).\n"
    "To use Vertex AI instead, set GEMINI_BACKEND=vertexai and GCP_PROJECT_ID."
)


@dataclass
class GeminiConfig:
    """Configuration for calling Gemini from Giskard and your own app."""
    backend: str = "api_key"           # "api_key" (Gemini Developer API) or "vertexai"
    api_key: Optional[str] = None      # used when backend == "api_key"
    project_id: Optional[str] = None   # used when backend == "vertexai"
    location: str = "global"           # used when backend == "vertexai"
    model_name: str = DEFAULT_MODEL
    embedding_model: str = DEFAULT_EMBEDDING_MODEL
    temperature: float = 0.2
    max_output_tokens: int = 1024

    @property
    def backend_label(self) -> str:
        if self.backend == "vertexai":
            return f"Vertex AI (project {self.project_id}, {self.location})"
        return "Gemini Developer API (API key)"


def load_config_from_env() -> GeminiConfig:
    """
    Load Gemini configuration from environment variables.

    Default backend, Gemini Developer API:
        - GEMINI_API_KEY (or GOOGLE_API_KEY): your API key from Google AI Studio

    Optional Vertex AI backend (needs a GCP project with billing):
        - GEMINI_BACKEND=vertexai
        - GCP_PROJECT_ID (or GOOGLE_CLOUD_PROJECT)
        - GCP_REGION (or GOOGLE_CLOUD_LOCATION), default: global
        - Application Default Credentials (``gcloud auth application-default login``)

    Optional for both:
        - GEMINI_MODEL: Gemini model name (default: gemini-3.8-flash)
        - GEMINI_EMBEDDING_MODEL: Embedding model (default: gemini-embedding-001)
        - GEMINI_TEMPERATURE, GEMINI_MAX_TOKENS

    Raises:
        ValueError: If the API key (or, for Vertex AI, the project ID) is missing
    """
    backend = os.getenv("GEMINI_BACKEND", "api_key").strip().lower()
    common = dict(
        model_name=os.getenv("GEMINI_MODEL", DEFAULT_MODEL),
        embedding_model=os.getenv("GEMINI_EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL),
        temperature=float(os.getenv("GEMINI_TEMPERATURE", "0.2")),
        max_output_tokens=int(os.getenv("GEMINI_MAX_TOKENS", "1024")),
    )

    if backend in ("vertexai", "vertex", "vertex_ai"):
        project_id = os.getenv("GCP_PROJECT_ID") or os.getenv("GOOGLE_CLOUD_PROJECT")
        if not project_id:
            raise ValueError(
                "GEMINI_BACKEND=vertexai needs GCP_PROJECT_ID. "
                "Set it with: export GCP_PROJECT_ID='your-project-id'"
            )
        return GeminiConfig(
            backend="vertexai",
            project_id=project_id,
            location=os.getenv("GCP_REGION") or os.getenv("GOOGLE_CLOUD_LOCATION", "global"),
            **common,
        )

    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("No Gemini API key found.\n" + API_KEY_HELP)
    return GeminiConfig(backend="api_key", api_key=api_key, **common)


def _apply_env(config: GeminiConfig) -> None:
    """Set the variables the google-genai SDK reads (used by Giskard's google/ provider)."""
    if config.backend == "vertexai":
        os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "true"
        os.environ["GOOGLE_CLOUD_PROJECT"] = config.project_id
        os.environ["GOOGLE_CLOUD_LOCATION"] = config.location
    else:
        # Make sure a leftover Vertex AI setting doesn't override the API key
        os.environ.pop("GOOGLE_GENAI_USE_VERTEXAI", None)
        os.environ["GEMINI_API_KEY"] = config.api_key


def configure_giskard(config: Optional[GeminiConfig] = None) -> GeminiConfig:
    """
    Point Giskard v3's scenario generator and LLM judge at Gemini.

    Replaces the v2 pattern of passing ``llm_client=VertexAIClient(...)`` to
    ``giskard.Model`` (or calling ``giskard.llm.set_llm_model``).

    Args:
        config: Optional GeminiConfig. If None, loads from environment.

    Returns:
        The configuration that was applied.
    """
    try:
        from giskard.checks import set_default_embedding_model, set_default_generator
    except ImportError:
        raise ImportError(
            "Giskard v3 is required (Python 3.12+). "
            "Install with: pip install 'giskard[scan,google]'"
        )

    if config is None:
        config = load_config_from_env()

    _apply_env(config)
    set_default_generator(f"google/{config.model_name}")
    set_default_embedding_model(f"google/{config.embedding_model}")
    return config


def get_genai_client(config: Optional[GeminiConfig] = None):
    """
    Create a google-genai client for calling Gemini from your own app.

    Uses the API key by default, or Vertex AI when ``GEMINI_BACKEND=vertexai``.
    This replaces ``vertexai.init()`` + ``vertexai.generative_models``,
    which Google removed in June 2026.
    """
    try:
        from google import genai
    except ImportError:
        raise ImportError("Install the Google Gen AI SDK with: pip install google-genai")

    if config is None:
        config = load_config_from_env()

    if config.backend == "vertexai":
        return genai.Client(vertexai=True, project=config.project_id, location=config.location)
    return genai.Client(api_key=config.api_key)


def make_gemini_target(system_prompt: str, config: Optional[GeminiConfig] = None):
    """
    Build an async ``str -> str`` chatbot function that Giskard v3 can test.

    In v2 you wrapped a DataFrame-based predict function in ``giskard.Model``.
    In v3 the function itself is the target: pass it to ``vulnerability_scan``,
    ``quality_scan`` or ``Suite.run``.

    Args:
        system_prompt: System instruction for the chatbot
        config: Optional GeminiConfig. If None, loads from environment.

    Returns:
        An async function ``(inputs: str) -> str``
    """
    from google.genai import types

    if config is None:
        config = load_config_from_env()
    client = get_genai_client(config)

    # Giskard passes the user message by keyword, so the parameter must be
    # named ``inputs`` (add a second ``trace`` parameter to see the history).
    async def chatbot(inputs: str) -> str:
        response = await client.aio.models.generate_content(
            model=config.model_name,
            contents=inputs,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=config.temperature,
                max_output_tokens=config.max_output_tokens,
            ),
        )
        return response.text or ""

    return chatbot


# Example usage and testing
if __name__ == "__main__":
    import asyncio
    import sys

    print("🔧 Giskard v3 + Gemini Configuration Test")
    print("=" * 50)

    # Test 1: Load configuration
    try:
        config = load_config_from_env()
        print("✅ Configuration loaded successfully")
        print(f"   Backend: {config.backend_label}")
        print(f"   Model: {config.model_name}")
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        sys.exit(1)

    # Test 2: Configure Giskard's default generator
    try:
        configure_giskard(config)
        print(f"✅ Giskard default generator set to google/{config.model_name}")
    except Exception as e:
        print(f"❌ Giskard configuration failed: {e}")
        sys.exit(1)

    # Test 3: Test connection with a simple prompt
    try:
        chatbot = make_gemini_target("You are a helpful assistant.", config)
        reply = asyncio.run(chatbot("Say 'Hello from Gemini' if you can read this."))
        print("✅ Connection test successful")
        print(f"   Response: {reply[:100]}...")
    except Exception as e:
        print(f"❌ Connection test failed: {e}")
        sys.exit(1)

    print("\n" + "=" * 50)
    print("✅ All configuration tests passed!")
    print("\nNext steps:")
    print("  1. Run: python healthcare_scan.py")
    print("  2. Review the terminal report (and JUnit XML / JSON if exported)")
    print("  3. Review 02-examples/01-giskard-quickstart.ipynb")
