"""JSON writer for BuildingData."""

from __future__ import annotations

from pathlib import Path

from mbp_data.models.building_data import BuildingData


def write_json(
    data: BuildingData,
    path: str | Path,
    *,
    indent: int = 2,
    exclude_none: bool = False,
) -> None:
    """Write a BuildingData to a JSON file.

    Args:
        data: BuildingData instance to serialize
        path: Target file path
        indent: JSON indentation level (default 2)
        exclude_none: If True, omit fields with None values

    Example:
        >>> data = BuildingData(version="5.0.1")
        >>> write_json(data, "out.json")
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    json_str = data.model_dump_json(
        by_alias=True, indent=indent, exclude_none=exclude_none
    )
    with open(path, "w", encoding="utf-8") as f:
        f.write(json_str)


def write_json_string(
    data: BuildingData,
    *,
    indent: int = 2,
    exclude_none: bool = False,
) -> str:
    """Serialize a BuildingData to a JSON string.

    Args:
        data: BuildingData instance to serialize
        indent: JSON indentation level (default 2)
        exclude_none: If True, omit fields with None values

    Returns:
        JSON string

    Example:
        >>> data = BuildingData(version="5.0.1")
        >>> json_str = write_json_string(data)
    """
    return data.model_dump_json(by_alias=True, indent=indent, exclude_none=exclude_none)
