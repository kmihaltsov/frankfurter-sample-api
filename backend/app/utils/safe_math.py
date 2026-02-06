"""Safe math utilities with division by zero guards."""


def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """Safely divide two numbers, returning default if denominator is zero."""
    if denominator == 0:
        return default
    return numerator / denominator


def calculate_pct_change(old_value: float, new_value: float) -> float | None:
    """Calculate percentage change between two values.

    Formula: ((new - old) / old) * 100

    Returns None if old_value is zero.
    """
    if old_value == 0:
        return None
    return ((new_value - old_value) / old_value) * 100
