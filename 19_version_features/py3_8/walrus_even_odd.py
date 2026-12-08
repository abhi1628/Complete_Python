# Requires: Python 3.8+
# PEP 572: assignment expressions (the walrus operator) assign inside an expression.
# Original training script; now takes the number as an argument instead of input()
# so it can run unattended: python walrus_even_odd.py 7
import sys

num = int(sys.argv[1]) if len(sys.argv) > 1 else 7
if (rem := num % 2) == 0:
    print(num, "is an even number with remainder", rem)
else:
    print(num, "is an odd number with remainder", rem)
