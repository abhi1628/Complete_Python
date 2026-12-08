"""Exception chaining (raise ... from ...), re-raising and inspecting tracebacks."""

import json
import logging
import traceback

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger("demo")


class ConfigError(Exception):
    pass


def load_config(text: str) -> dict:
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise ConfigError("config file is not valid JSON") from exc


def process(value: str) -> int:
    try:
        return int(value)
    except ValueError:
        log.warning("bad value %r, re-raising", value)
        raise  # re-raise the same exception with its original traceback


def main() -> None:
    try:
        load_config("{bad json")
    except ConfigError as exc:
        print("error:", exc)
        print("caused by:", repr(exc.__cause__))

    try:
        process("x")
    except ValueError:
        print("last traceback line:", traceback.format_exc().splitlines()[-1])

    # Implicit chaining: an error raised while handling another sets __context__
    try:
        try:
            {}["missing"]
        except KeyError:
            1 / 0  # noqa: B018
    except ZeroDivisionError as exc:
        print("context:", repr(exc.__context__))

    # add_note (3.11+) attaches extra information to an exception
    try:
        raise ValueError("invalid row")
    except ValueError as exc:
        exc.add_note("while importing line 42 of data.csv")
        print(exc, exc.__notes__)


if __name__ == "__main__":
    main()
