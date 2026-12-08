_FACTORS = {"mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0}


def convert(value: float, src: str, dst: str) -> float:
    return value * _FACTORS[src] / _FACTORS[dst]
