# Requires: Python 3.10+
# 3.10 made syntax errors point at the real problem. Each example compiles a
# broken snippet and prints the message. better_error_tracking.py is the
# original hands-on version of these examples.

broken = {
    "unclosed brace": "avengers = {'old': 'steve', 'rich': 'tony'\nprint(avengers)",
    "unclosed bracket": "print('List:', [x for x in range(10))",
    "missing comma": "heroes = ['tony' 'steve', 'thor' 1]",
    "missing value in dict": "avengers = {'old': 'steve', 'rich': }",
    "except without brackets (before 3.14)": "try:\n    pass\nexcept ValueError, AttributeError as e:\n    pass",
    "missing colon": "if num > 1\n    print('True')",
    "= instead of ==": "if num = 1:\n    print('True')",
    "starred in f-string": "print(f'The Original Avengers are {*old_avengers}')",
    "missing indentation": "if num > 5:\nprint('True')",
}

for label, code in broken.items():
    try:
        compile(code, "<example>", "exec")
        print(f"{label:40} compiles fine")
    except SyntaxError as exc:
        print(f"{label:40} line {exc.lineno}: {exc.msg}")

# Runtime NameError and AttributeError gained "Did you mean" suggestions.
# They are added when the interpreter prints an uncaught traceback, so run
# a tiny program in a subprocess and show its last line.
import subprocess  # noqa: E402
import sys  # noqa: E402

result = subprocess.run(
    [sys.executable, "-c", "avengers_list = ['steve']\nprint(avenger_list)"],
    capture_output=True,
    text=True,
)
print(result.stderr.strip().splitlines()[-1])
