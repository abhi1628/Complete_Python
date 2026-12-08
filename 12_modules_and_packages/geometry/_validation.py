"""A leading underscore marks a module as internal to the package."""


def require_positive(value: float, name: str) -> float:
    if value <= 0:
        raise ValueError(f"{name} must be positive")
    return value
