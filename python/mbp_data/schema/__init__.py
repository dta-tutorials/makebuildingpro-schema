"""Embedded JSON Schema files."""

from importlib import resources
from pathlib import Path
import json
from typing import Any


def load_schema(version: str = "5.0.1") -> dict[str, Any]:
    """Load the embedded JSON Schema for the given version.

    Args:
        version: Schema version string (default "5.0.1")

    Returns:
        Parsed JSON Schema as dict

    Raises:
        FileNotFoundError: If the requested schema version is not embedded
    """
    filename = f"v{version.replace('.', '_')}.json"
    try:
        # Python 3.9+ importlib.resources
        with resources.files("mbp_data.schema").joinpath(filename).open(
            "r", encoding="utf-8"
        ) as f:
            return json.load(f)
    except (FileNotFoundError, AttributeError):
        # Fallback for older or unusual environments
        schema_path = Path(__file__).parent / filename
        if not schema_path.exists():
            raise FileNotFoundError(
                f"Schema version {version} not embedded. Available: {list_versions()}"
            )
        with open(schema_path, "r", encoding="utf-8") as f:
            return json.load(f)


def list_versions() -> list[str]:
    """List all embedded schema versions."""
    schema_dir = Path(__file__).parent
    versions = []
    for f in schema_dir.glob("v*.json"):
        versions.append(f.stem.replace("v", "").replace("_", "."))
    return sorted(versions)
