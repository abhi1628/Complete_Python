"""Runs with `python -m geometry` from the 12_modules_and_packages folder."""

from . import Circle, Rectangle, __version__, convert

print(f"geometry {__version__}")
print("circle r=1 area:", round(Circle(1).area(), 3))
print("rectangle 2x3 area:", Rectangle(2, 3).area())
print("1 km in cm:", convert(1, "km", "cm"))
