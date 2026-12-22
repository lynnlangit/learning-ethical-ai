"""
Gemini configuration helpers for Giskard v3.

These helpers use the **Gemini API** with a free API key from Google AI Studio
(https://aistudio.google.com/apikey).

How it fits together in Giskard v3:

* The system under test is a plain (sync or async) Python function,
  ``str -> str`` for a single-turn chatbot.
* Giskard's own LLM calls (scenario generation and LLM-as-judge checks) go
  through a *default generator*, set with ``set_default_generator()`` or the
  ``GISKARD_CHECKS_DEFAULT_MODEL`` environment variable, using a
  ``provider/model`` string such as ``google/gemini-3.5-flash-lite``.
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

# Override these with environment variables if you want to use different models.
DEFAULT_MODEL = "gemini-3.5-flash-lite"
DEFAULT_EMBEDDING_MODEL = "gemini-embedding-001"
DEFAULT_RPM = 10  # requests per minute; free keys allow about 15 on this model

API_KEY_HELP = (
    "Set a Gemini API key with: export GEMINI_API_KEY='your-api-key'\n"
    "Get a free key at https://aistudio.google.com/apikey"
)

_LIMITERS = {}  # one shared limiter per model and rate


@dataclass
class GeminiConfig:
    """Configuration for calling Gemini from Giskard and your own app."""
    api_key: str
    model_name: str = DEFAULT_MODEL
    embedding_model: str = DEFAULT_EMBEDDING_MODEL
    temperature: float = 0.2
    max_output_tokens: int = 1024
    requests_per_minute: int = DEFAULT_RPM


def load_config_from_env() -> GeminiConfig:
    """
    Load Gemini configuration from environment variables.

    Required:
        - GEMINI_API_KEY (or GOOGLE_API_KEY): your API key from Google AI Studio

    Optional:
        - GEMINI_MODEL: Gemini model name (default: gemini-3.5-flash-lite)
        - GEMINI_EMBEDDING_MODEL: Embedding model (default: gemini-embedding-001)
        - GEMINI_RPM: Requests per minute shared by Giskard and your app (default: 10)
        - GEMINI_TEMPERATURE, GEMINI_MAX_TOKENS

    Raises:
        ValueError: If the API key is missing
    """
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("No Gemini API key found.\n" + API_KEY_HELP)
    return GeminiConfig(
        api_key=api_key,
        model_name=os.getenv("GEMINI_MODEL", DEFAULT_MODEL),
        embedding_model=os.getenv("GEMINI_EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL),
        temperature=float(os.getenv("GEMINI_TEMPERATURE", "0.2")),
        max_output_tokens=int(os.getenv("GEMINI_MAX_TOKENS", "1024")),
        requests_per_minute=int(os.getenv("GEMINI_RPM", str(DEFAULT_RPM))),
    )


def _apply_env(config: GeminiConfig) -> None:
    """Set the variables the google-genai SDK reads (used by Giskard's google/ provider)."""
    # Use the Gemini API even if this shell is set up for another Google backend
    os.environ.pop("GOOGLE_GENAI_USE_VERTEXAI", None)
    os.environ["GEMINI_API_KEY"] = config.api_key


def _rate_limiter(config: GeminiConfig):
    """
    Return the limiter for this configuration.

    Google counts requests per project and model, so Giskard and your app must
    share one limiter.
    """
    from giskard.core import MinIntervalRateLimiter

    rpm = config.requests_per_minute
    limiter_id = f"gemini-{config.model_name}-{rpm}"
    if limiter_id not in _LIMITERS:
        _LIMITERS[limiter_id] = MinIntervalRateLimiter.from_rpm(rpm)
    return _LIMITERS[limiter_id]


def configure_giskard(config: Optional[GeminiConfig] = None) -> GeminiConfig:
    """
    Point Giskard v3's scenario generator and LLM judge at Gemini.

    Replaces v2's ``giskard.llm.set_llm_model``.

    Args:
        config: Optional GeminiConfig. If None, loads from environment.

    Returns:
        The configuration that was applied.
    """
    try:
        from giskard.agents import Generator
        from giskard.checks import set_default_embedding_model, set_default_generator
    except ImportError:
        raise ImportError(
            "Giskard v3 is required (Python 3.12+). "
            "Install with: pip install 'giskard[scan,google]'"
        )

    if config is None:
        config = load_config_from_env()

    _apply_env(config)
    generator = Generator(model=f"google/{config.model_name}")
    generator = generator.with_rate_limiter(_rate_limiter(config))
    set_default_generator(generator.with_retries(4, base_delay=15))
    set_default_embedding_model(f"google/{config.embedding_model}")
    return config


def get_genai_client(config: Optional[GeminiConfig] = None):
    """
    Create a google-genai client for calling Gemini from your own app.
    """
    try:
        from google import genai
        from google.genai import types
    except ImportError:
        raise ImportError("Install the Google Gen AI SDK with: pip install google-genai")

    if config is None:
        config = load_config_from_env()

    # If Gemini reports a rate limit (429), wait and try again instead of failing
    retry = types.HttpRetryOptions(attempts=4, initial_delay=15)
    return genai.Client(
        api_key=config.api_key,
        http_options=types.HttpOptions(retry_options=retry),
    )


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
    rate_limiter = _rate_limiter(config)

    # Giskard passes the user message by keyword, so the parameter must be
    # named ``inputs`` (add a second ``trace`` parameter to see the history).
    async def chatbot(inputs: str) -> str:
        async with rate_limiter.throttle():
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
    print("  3. Open the Colab quickstart: https://colab.research.google.com/github/lynnlangit/learning-ethical-ai/blob/main/02-examples/01-giskard-quickstart.ipynb")
