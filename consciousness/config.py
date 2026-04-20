"""Configuration loader."""

import os
from pathlib import Path
import yaml


DEFAULT_CONFIG_PATH = "config/config.yaml"


def load_config(path: str | None = None) -> dict:
    """Load configuration from YAML file."""
    config_path = Path(path or os.environ.get("CONSCIOUSNESS_CONFIG", DEFAULT_CONFIG_PATH))
    if not config_path.exists():
        raise FileNotFoundError(
            f"Config not found at {config_path}. "
            f"Copy config/config.example.yaml to {config_path} and add your API key."
        )
    with open(config_path) as f:
        return yaml.safe_load(f)
