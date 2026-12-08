"""contextlib: generator-based context managers and ready-made helpers."""

import io
import os
import tempfile
from contextlib import ExitStack, chdir, closing, contextmanager, redirect_stdout, suppress


@contextmanager
def tag(name: str):
    print(f"<{name}>")
    try:
        yield
    finally:
        print(f"</{name}>")


@contextmanager
def temporary_env(**values):
    old = {k: os.environ.get(k) for k in values}
    os.environ.update(values)
    try:
        yield
    finally:
        for key, value in old.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


class Connection:
    def close(self):
        print("connection closed")


def main() -> None:
    with tag("html"), tag("body"):
        print("content")

    with temporary_env(APP_MODE="test"):
        print("inside:", os.environ["APP_MODE"])
    print("outside:", os.environ.get("APP_MODE"))

    with suppress(FileNotFoundError):
        os.remove("does-not-exist.txt")
    print("missing file ignored")

    buffer = io.StringIO()
    with redirect_stdout(buffer):
        print("captured")
    print("buffer holds:", buffer.getvalue().strip())

    with closing(Connection()):
        pass

    with tempfile.TemporaryDirectory() as tmp, chdir(tmp):  # chdir is 3.11+
        print("cwd is temp dir:", os.path.samefile(os.getcwd(), tmp))

    # ExitStack manages a dynamic number of context managers
    with tempfile.TemporaryDirectory() as tmp:
        paths = [os.path.join(tmp, f"part{i}.txt") for i in range(3)]
        with ExitStack() as stack:
            files = [stack.enter_context(open(p, "w", encoding="utf-8")) for p in paths]
            for i, f in enumerate(files):
                f.write(f"part {i}")
        print("all closed:", all(f.closed for f in files))


if __name__ == "__main__":
    main()
