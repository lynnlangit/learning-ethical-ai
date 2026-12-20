"""
Vertex AI (Gemini) configuration helpers for Giskard v3.

Giskard v3 no longer has ``Model``/``Dataset`` wrappers or a
``VertexAIClient``. Instead:

* The system under test is a plain (sync or async) Python function,
  ``str -> str`` for a single-turn chatbot.
* Giskard's own LLM calls (scenario generation and LLM-as-judge checks) go
  through a *default generator*, set with ``set_default_generator()`` or the
  ``GISKARD_CHECKS_DEFAULT_MODEL`` environment variable, using a
  ``provider/model`` string such as ``google/gemini-3.8-flash``.
* The ``google/`` provider uses the ``google-genai`` SDK. Setting
  ``GOOGLE_GENAI_USE_VERTEXAI=true`` plus ``GOOGLE_CLOUD_PROJECT`` and
  ``GOOGLE_CLOUD_LOCATION`` routes those calls through Vertex AI with your
  Application Default Credentials (no API key needed).

Usage:
    from config_vertexai import configure_giskard, get_genai_client

    config = configure_giskard()      # Giskard judges/generators -> Gemini on Vertex AI
    client = get_genai_client(config) # google-genai client for your own app

Requirements (Python 3.12+):
    pip install "giskard[scan,google]" google-genai
"""

import os
from dataclasses import dataclass
from typing import Optional

# Gemini 2.0 Flash and the vertexai.generative_models SDK module were shut
# down in June 2026. Override these with environment variables if your
# project or region uses different models.
DEFAULT_MODEL = "gemini-3.8-flash"
DEFAULT_EMBEDDING_MODEL = "gemini-embedding-001"


@dataclass
class VertexAIConfig:
    """Configuration for Vertex AI integration"""
    project_id: str
    location: str = "global"
    model_name: str = DEFAULT_MODEL
    embedding_model: str = DEFAULT_EMBEDDING_MODEL
    temperature: float = 0.2
    max_output_tokens: int = 1024


def load_config_from_env() -> VertexAIConfig:
    """
    Load Vertex AI configuration from environment variables.

    Required environment variables:
        - GCP_PROJECT_ID (or GOOGLE_CLOUD_PROJECT): Your GCP project ID

    Authentication uses Application Default Credentials, either from
    ``gcloud auth application-default login`` or from a service account key
    in ``GOOGLE_APPLICATION_CREDENTIALS``.

    Optional environment variables:
        - GCP_REGION (or GOOGLE_CLOUD_LOCATION): Vertex AI location
          (default: global, which Gemini 3.x models require on Vertex AI)
        - VERTEX_MODEL: Gemini model name (default: gemini-3.8-flash)
        - VERTEX_EMBEDDING_MODEL: Embedding model (default: gemini-embedding-001)
        - VERTEX_TEMPERATURE, VERTEX_MAX_TOKENS

    Raises:
        ValueError: If the project ID is missing
    """
    project_id = os.getenv("GCP_PROJECT_ID") or os.getenv("GOOGLE_CLOUD_PROJECT")
    if not project_id:
        raise ValueError(
            "GCP_PROJECT_ID environment variable is required. "
            "Set it with: export GCP_PROJECT_ID='your-project-id'"
        )

    return VertexAIConfig(
        project_id=project_id,
        location=os.getenv("GCP_REGION") or os.getenv("GOOGLE_CLOUD_LOCATION", "global"),
        model_name=os.getenv("VERTEX_MODEL", DEFAULT_MODEL),
        embedding_model=os.getenv("VERTEX_EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL),
        temperature=float(os.getenv("VERTEX_TEMPERATURE", "0.2")),
        max_output_tokens=int(os.getenv("VERTEX_MAX_TOKENS", "1024")),
    )


def configure_giskard(config: Optional[VertexAIConfig] = None) -> VertexAIConfig:
    """
    Point Giskard v3 at Gemini on Vertex AI.

    Replaces the v2 pattern of passing ``llm_client=VertexAIClient(...)`` to
    ``giskard.Model`` (or calling ``giskard.llm.set_llm_model``).

    Args:
        config: Optional VertexAIConfig. If None, loads from environment.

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

    # The google-genai SDK (used by both Giskard's google/ provider and your
    # own app code) reads these variables to route calls through Vertex AI.
    os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "true"
    os.environ["GOOGLE_CLOUD_PROJECT"] = config.project_id
    os.environ["GOOGLE_CLOUD_LOCATION"] = config.location

    set_default_generator(f"google/{config.model_name}")
    set_default_embedding_model(f"google/{config.embedding_model}")
    return config


def get_genai_client(config: Optional[VertexAIConfig] = None):
    """
    Create a google-genai client for calling Gemini on Vertex AI.

    This replaces ``vertexai.init()`` + ``vertexai.generative_models``,
    which Google removed in June 2026.
    """
    try:
        from google import genai
    except ImportError:
        raise ImportError("Install the Google Gen AI SDK with: pip install google-genai")

    if config is None:
        config = load_config_from_env()

    return genai.Client(vertexai=True, project=config.project_id, location=config.location)


def make_gemini_target(system_prompt: str, config: Optional[VertexAIConfig] = None):
    """
    Build an async ``str -> str`` chatbot function that Giskard v3 can test.

    In v2 you wrapped a DataFrame-based predict function in ``giskard.Model``.
    In v3 the function itself is the target: pass it to ``vulnerability_scan``,
    ``quality_scan`` or ``Suite.run``.

    Args:
        system_prompt: System instruction for the chatbot
        config: Optional VertexAIConfig. If None, loads from environment.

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

    print("🔧 Giskard v3 + Vertex AI Configuration Test")
    print("=" * 50)

    # Test 1: Load configuration
    try:
        config = load_config_from_env()
        print("✅ Configuration loaded successfully")
        print(f"   Project: {config.project_id}")
        print(f"   Location: {config.location}")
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
        reply = asyncio.run(chatbot("Say 'Hello from Vertex AI' if you can read this."))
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
