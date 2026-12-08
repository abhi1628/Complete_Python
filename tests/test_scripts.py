"""Runs every example script in the topic folders and checks it exits cleanly.

Scripts in 19_version_features declare the version they need in a
"# Requires: Python 3.X+" header and are skipped on older interpreters.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
TOPIC_DIRS = sorted(p for p in ROOT.iterdir() if p.is_dir() and re.match(r"\d\d_", p.name))
SKIP_PARTS = {"geometry"}  # package modules, imported by the scripts next to them
REQUIRES = re.compile(r"#\s*Requires:\s*Python\s*(\d+)\.(\d+)")


def example_scripts() -> list[Path]:
    scripts = []
    for folder in TOPIC_DIRS:
        for path in sorted(folder.rglob("*.py")):
            if path.name.startswith("test_") or SKIP_PARTS & set(path.parts):
                continue
            scripts.append(path)
    return scripts


def required_version(path: Path) -> tuple[int, int]:
    match = REQUIRES.search(path.read_text(encoding="utf-8")[:500])
    return (int(match[1]), int(match[2])) if match else (3, 11)


@pytest.mark.parametrize("script", example_scripts(), ids=lambda p: p.relative_to(ROOT).as_posix())
def test_script_runs(script: Path) -> None:
    needed = required_version(script)
    if sys.version_info[:2] < needed:
        pytest.skip(f"needs Python {needed[0]}.{needed[1]}+")
    result = subprocess.run(
        [sys.executable, script.name],
        cwd=script.parent,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, f"{script.name} failed:\n{result.stderr[-2000:]}"


def test_every_version_script_declares_its_version() -> None:
    for path in (ROOT / "19_version_features").rglob("*.py"):
        assert REQUIRES.search(path.read_text(encoding="utf-8")[:500]), path
