"""Base Pydantic configuration for all MBP models."""

from __future__ import annotations

from typing import Any
from pydantic import BaseModel, ConfigDict


class MBPBaseModel(BaseModel):
    """Base class for all MBP data models.

    Configuration:
    - `populate_by_name=True`: Allow both Python field name and JSON alias
    - `extra="allow"`: Forward-compat — preserve unknown fields
    - `str_strip_whitespace=True`: Trim whitespace from string inputs
    """

    model_config = ConfigDict(
        populate_by_name=True,
        extra="allow",
        str_strip_whitespace=True,
        validate_assignment=False,  # Allow mutation without re-validation (perf)
    )

    def to_dict(self, by_alias: bool = True, exclude_none: bool = False) -> dict[str, Any]:
        """Export to dict using JSON-style keys (PascalCase).

        Args:
            by_alias: Use JSON aliases (PascalCase) instead of Python names (snake_case)
            exclude_none: Skip fields with None values

        Returns:
            Dict representation suitable for JSON serialization
        """
        return self.model_dump(by_alias=by_alias, exclude_none=exclude_none, mode="json")
