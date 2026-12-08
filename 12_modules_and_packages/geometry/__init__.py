"""A small package used by the examples in this folder.

__init__.py runs on first import and decides what the package exposes.
"""

from .shapes import Circle, Rectangle
from .units import convert

__all__ = ["Circle", "Rectangle", "convert"]
__version__ = "1.0.0"
