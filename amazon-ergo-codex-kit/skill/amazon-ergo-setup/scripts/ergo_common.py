"""Shared, nonsecret profile validation for the giveaway helpers (Python 3.11+)."""
import os
import re
import tomllib
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
MODELS = {"global.amazon.ergo-1.0", "us.amazon.ergo-1.0"}


def profile_path():
    configured = os.environ.get("CODEX_HOME")
    home = Path(configured).expanduser() if configured else Path.home() / ".codex"
    return home / "ergo.config.toml"


def load_profile(path=None):
    path = Path(path) if path else profile_path()
    with path.open("rb") as handle:
        config = tomllib.load(handle)
    if config.get("model") not in MODELS:
        raise ValueError("Use a supported Ergo inference profile ID.")
    if config.get("model_provider") != "bedrock-runtime":
        raise ValueError("This helper expects the kit's bedrock-runtime provider.")
    provider = config.get("model_providers", {}).get("bedrock-runtime", {})
    match = re.fullmatch(
        r"https://bedrock-runtime\.([a-z]{2}-[a-z]+-\d+)\.amazonaws\.com/openai/v1",
        provider.get("base_url", ""),
    )
    if not match:
        raise ValueError("Expected a direct commercial AWS Bedrock Runtime HTTPS URL.")
    if provider.get("env_key") != "AWS_BEARER_TOKEN_BEDROCK":
        raise ValueError("The provider must reference AWS_BEARER_TOKEN_BEDROCK.")
    if provider.get("wire_api") != "responses":
        raise ValueError("The provider must use the Responses API.")
    if config.get("web_search") != "disabled":
        raise ValueError("Set web_search to disabled for the Ergo route.")
    if config.get("model_reasoning_effort") not in {"low", "medium", "high", "xhigh", "max"}:
        raise ValueError("Use a supported nonzero reasoning effort.")
    if config["model"].startswith("us.") and not match[1].startswith("us-"):
        raise ValueError("The US inference profile requires a supported US source region.")
    return config, provider, match[1]
