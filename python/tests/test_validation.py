"""Validation tests."""

from __future__ import annotations

import pytest

from mbp_data import BuildingData, Validator
from mbp_data.schema import load_schema, list_versions


def test_schema_loadable() -> None:
    """The embedded JSON Schema must load and have expected metadata."""
    schema = load_schema("5.0.1")
    assert schema["title"].startswith("MakeBuildingPro BuildingData")
    assert schema["type"] == "object"
    assert "properties" in schema
    # 47 top-level properties as of v5.0.1
    assert len(schema["properties"]) == 47


def test_list_versions() -> None:
    """At least one schema version must be embedded."""
    versions = list_versions()
    assert "5.0.1" in versions


def test_validator_minimum() -> None:
    """A minimal BuildingData must pass schema validation."""
    data = BuildingData(version="5.0.1")
    result = Validator().validate(data)
    # Must succeed even if empty (because all collections are optional)
    assert result.is_valid, f"Unexpected errors: {result.errors}"


def test_validator_returns_result() -> None:
    """Validator must always return a ValidationResult."""
    data = BuildingData(version="5.0.1")
    result = Validator().validate(data)
    assert hasattr(result, "errors")
    assert hasattr(result, "warnings")
    assert hasattr(result, "is_valid")
