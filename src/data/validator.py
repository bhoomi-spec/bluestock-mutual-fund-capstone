"""Dataset schema validation and error reporting."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

import pandas as pd


@dataclass
class ValidationResult:
    """Outcome of validating a dataset file."""

    name: str
    path: Path
    valid: bool
    rows: int = 0
    columns: list[str] = field(default_factory=list)
    missing_columns: list[str] = field(default_factory=list)
    error: str | None = None


def validate_file(path: Path, required_columns: Iterable[str] | None = None) -> ValidationResult:
    """Validate that a CSV exists and contains expected columns."""
    name = path.stem
    if not path.exists():
        return ValidationResult(
            name=name,
            path=path,
            valid=False,
            error=f"Dataset not found: {path}",
        )

    try:
        df = pd.read_csv(path, nrows=5)
    except Exception as exc:  # noqa: BLE001
        return ValidationResult(
            name=name,
            path=path,
            valid=False,
            error=f"Failed to read {path.name}: {exc}",
        )

    columns = list(df.columns)
    missing: list[str] = []
    if required_columns:
        missing = [col for col in required_columns if col not in columns]

    return ValidationResult(
        name=name,
        path=path,
        valid=len(missing) == 0,
        rows=0,
        columns=columns,
        missing_columns=missing,
        error=(
            f"Missing columns in {path.name}: {', '.join(missing)}"
            if missing
            else None
        ),
    )


def format_validation_errors(results: list[ValidationResult]) -> str:
    """Format validation failures for display."""
    errors = [r for r in results if not r.valid]
    if not errors:
        return ""
    lines = ["**Data validation issues detected:**"]
    for result in errors:
        detail = result.error or "Unknown validation error"
        lines.append(f"- `{result.path.name}`: {detail}")
    return "\n".join(lines)
