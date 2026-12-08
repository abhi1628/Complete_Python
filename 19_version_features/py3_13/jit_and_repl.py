# Requires: Python 3.13+
# Features of the interpreter itself that are not visible in code:
#
# New interactive shell (REPL), 3.13: multi-line editing with history, colour,
#   F1 help, F2 history browsing, F3 paste mode, and `exit`/`quit` without ().
#   Set PYTHON_BASIC_REPL=1 to get the old one.
# Coloured tracebacks by default (PYTHON_COLORS=0 or NO_COLOR to turn off).
# Experimental JIT compiler (PEP 744): off unless CPython was built with
#   --enable-experimental-jit; then PYTHON_JIT=1 turns it on.
# Free-threaded build (PEP 703): see free_threading.py.
import sys
import sysconfig

print("Python", sys.version.split()[0])
print("JIT built in:", "--enable-experimental-jit" in (sysconfig.get_config_var("CONFIG_ARGS") or ""))
jit = getattr(sys, "_jit", None)  # 3.14+ exposes sys._jit
if jit is not None:
    print("JIT available:", jit.is_available(), "| enabled:", jit.is_enabled())
print("GIL enabled:", sys._is_gil_enabled())
