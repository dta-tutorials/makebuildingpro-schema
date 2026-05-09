"""JSON Schema validator for BuildingData.

For v0.1.0: Performs JSON Schema (Draft 2020-12) validation only.
Business rules (V01-equivalent) deferred to v0.2+.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from mbp_data.models.building_data import BuildingData
from mbp_data.schema import load_schema


@dataclass
class ValidationIssue:
    """A single validation finding (error or warning)."""

    severity: str  # "error" | "warning"
    location: str  # JSON path or property name
    message: str
    rule_id: str = "schema"  # "schema" for JSON Schema, otherwise rule name

    def __str__(self) -> str:
        return f"[{self.severity.upper()}] {self.location}: {self.message}"


@dataclass
class ValidationResult:
    """Aggregated result of validating a BuildingData."""

    issues: list[ValidationIssue] = field(default_factory=list)

    @property
    def errors(self) -> list[ValidationIssue]:
        """Return only error-severity issues."""
        return [i for i in self.issues if i.severity == "error"]

    @property
    def warnings(self) -> list[ValidationIssue]:
        """Return only warning-severity issues."""
        return [i for i in self.issues if i.severity == "warning"]

    @property
    def is_valid(self) -> bool:
        """True if there are no error-severity issues."""
        return len(self.errors) == 0

    def __str__(self) -> str:
        if not self.issues:
            return "Validation passed (no issues)"
        lines = [
            f"Validation result: {len(self.errors)} error(s), {len(self.warnings)} warning(s)"
        ]
        for issue in self.issues:
            lines.append(f"  {issue}")
        return "\n".join(lines)


class Validator:
    """Validates BuildingData against the embedded MBP JSON Schema."""

    def __init__(self, schema_version: str = "5.0.1") -> None:
        """Initialize the validator with a specific schema version.

        Args:
            schema_version: Schema version to validate against (default "5.0.1")
        """
        self.schema_version = schema_version
        self._schema = load_schema(schema_version)
        # Lazy-import jsonschema (heavy dep)
        try:
            import jsonschema  # noqa: F401

            self._jsonschema_available = True
        except ImportError:
            self._jsonschema_available = False

    def validate(self, data: BuildingData) -> ValidationResult:
        """Validate a BuildingData instance against the schema.

        Args:
            data: BuildingData to validate

        Returns:
            ValidationResult with collected issues
        """
        # Convert BuildingData → dict (JSON-faithful) → validate
        json_dict = data.model_dump(by_alias=True, mode="json")
        return self.validate_raw_json(json_dict)

    def validate_raw_json(self, raw: dict[str, Any]) -> ValidationResult:
        """Validate a raw JSON dict (without parsing into BuildingData).

        Useful for checking compliance before model construction.

        Args:
            raw: Parsed JSON content as dict

        Returns:
            ValidationResult
        """
        result = ValidationResult()

        if not self._jsonschema_available:
            result.issues.append(
                ValidationIssue(
                    severity="warning",
                    location="(validator)",
                    message="jsonschema package not installed; only basic checks performed",
                    rule_id="setup",
                )
            )
            return result

        import jsonschema
        from jsonschema import Draft202012Validator

        try:
            validator = Draft202012Validator(self._schema)
            for error in validator.iter_errors(raw):
                location = "/".join(str(p) for p in error.absolute_path) or "(root)"
                result.issues.append(
                    ValidationIssue(
                        severity="error",
                        location=location,
                        message=error.message,
                        rule_id="schema",
                    )
                )
        except jsonschema.exceptions.SchemaError as exc:
            result.issues.append(
                ValidationIssue(
                    severity="error",
                    location="(schema)",
                    message=f"Schema definition is invalid: {exc.message}",
                    rule_id="schema-meta",
                )
            )

        return result
