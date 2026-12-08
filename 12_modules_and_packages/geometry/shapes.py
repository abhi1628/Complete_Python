import math

from ._validation import require_positive  # relative import within the package


class Circle:
    def __init__(self, radius: float):
        self.radius = require_positive(radius, "radius")

    def area(self) -> float:
        return math.pi * self.radius**2


class Rectangle:
    def __init__(self, width: float, height: float):
        self.width = require_positive(width, "width")
        self.height = require_positive(height, "height")

    def area(self) -> float:
        return self.width * self.height
