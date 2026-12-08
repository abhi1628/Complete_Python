# Requires: Python 3.15+
# PEP 810: `lazy import` defers loading a module until a name from it is first used.
# Useful for CLIs and large apps where many imports are only needed on some paths.
# Allowed only at module level (not inside functions, classes or try blocks).
import sys

lazy import json
lazy from decimal import Decimal

print("json loaded yet?   ", "json" in sys.modules)
print("decimal loaded yet?", "decimal" in sys.modules)

print(json.dumps({"price": str(Decimal("9.99"))}))  # first use triggers the real import

print("json loaded now?   ", "json" in sys.modules)
print("decimal loaded now?", "decimal" in sys.modules)
print("lazy import mode:", sys.get_lazy_imports())
