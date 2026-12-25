"""Validate per-invocation retention budgets before destructive work."""

from __future__ import annotations


def validate_retention_cap(value: object, key: str) -> int | None:
    """Return a positive unit cap, or ``None`` for explicit unlimited mode.

    Invalid configuration raises so scheduled cleanup fails closed. Booleans
    and numeric strings are not valid integer budgets.
    """
    if value is None or (type(value) is int and value == 0):
        return None
    if type(value) is not int or value < 0:
        raise ValueError(f"{key} must be a nonnegative integer or None")
    return value
