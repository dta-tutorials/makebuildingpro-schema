"""JSON reader for BuildingData."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mbp_data.models.building_data import BuildingData


def read_json(path: str | Path) -> BuildingData:
    """Read a BuildingData JSON file from disk.

    Args:
        path: Path to the JSON file (string or Path object)

    Returns:
        Parsed BuildingData instance

    Raises:
        FileNotFoundError: If the file doesn't exist
        pydantic.ValidationError: If the JSON doesn't match the schema (in strict mode)

    Example:
        >>> data = read_json("project.json")
        >>> print(data.summary())
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    with open(path, "r", encoding="utf-8") as f:
        raw: dict[str, Any] = json.load(f)
    return BuildingData.model_validate(raw)


def read_json_string(json_str: str) -> BuildingData:
    """Parse a BuildingData JSON string.

    Args:
        json_str: JSON content as string

    Returns:
        Parsed BuildingData instance

    Example:
        >>> data = read_json_string('{"version": "5.0.1", ...}')
    """
    raw = json.loads(json_str)
    return BuildingData.model_validate(raw)
