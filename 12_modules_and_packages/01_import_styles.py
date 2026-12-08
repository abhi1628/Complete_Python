"""Ways to import, and what an import actually does."""

import math
import sys
from collections import Counter as Tally
from os import path

import geometry
from geometry import Circle, convert
from geometry.shapes import Rectangle


def main() -> None:
    print(math.sqrt(16), path.join("a", "b"), Tally("aab").most_common(1))
    print(Circle(1).area(), Rectangle(2, 3).area(), convert(250, "cm", "m"))
    print("package version:", geometry.__version__, "| public names:", geometry.__all__)

    # A module is imported once and cached in sys.modules
    print("geometry cached:", "geometry" in sys.modules, "| shapes cached:", "geometry.shapes" in sys.modules)
    print("geometry loaded from:", geometry.__file__.replace("\\", "/").split("/")[-2:])

    # sys.path is the list of folders searched for imports; the script's own folder is first
    print("first search path entry ends with:", sys.path[0].replace("\\", "/").split("/")[-1])

    # `from module import *` imports the names listed in __all__; avoid it outside the REPL.


if __name__ == "__main__":
    main()
