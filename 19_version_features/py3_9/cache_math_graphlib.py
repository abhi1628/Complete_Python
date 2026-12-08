# Requires: Python 3.9+
# functools.cache, math.lcm and multi-argument gcd, graphlib.TopologicalSorter.
import math
from functools import cache
from graphlib import TopologicalSorter


@cache  # unbounded lru_cache with a simpler name
def ways(n: int) -> int:
    """Number of ways to climb n stairs taking 1 or 2 steps."""
    return 1 if n < 2 else ways(n - 1) + ways(n - 2)


print(ways(50))
print(math.gcd(12, 18, 24), math.lcm(4, 6, 10))

# Build order for tasks with dependencies
deps = {"deploy": {"test", "build"}, "test": {"build"}, "build": {"install"}}
print(list(TopologicalSorter(deps).static_order()))
