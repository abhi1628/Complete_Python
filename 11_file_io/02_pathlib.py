"""pathlib: object-oriented paths that work on every OS."""

import tempfile
from pathlib import Path


def main() -> None:
    root = Path(tempfile.mkdtemp())
    project = root / "project"
    (project / "src" / "pkg").mkdir(parents=True)
    (project / "src" / "pkg" / "__init__.py").write_text("", encoding="utf-8")
    (project / "src" / "pkg" / "core.py").write_text("print('core')\n", encoding="utf-8")
    (project / "README.md").write_text("# Project\n", encoding="utf-8")

    p = project / "src" / "pkg" / "core.py"
    print(p.name, p.stem, p.suffix, p.parent.name, p.relative_to(root).as_posix())
    print(p.with_suffix(".txt").name, p.exists(), p.is_file(), p.parent.is_dir())

    print(sorted(f.relative_to(project).as_posix() for f in project.rglob("*.py")))
    print(sorted(f.name for f in project.iterdir()))

    print(p.read_text(encoding="utf-8").strip(), p.stat().st_size, "bytes")

    renamed = p.rename(p.with_name("main.py"))
    print("renamed to", renamed.name)
    renamed.unlink()
    print("deleted:", not renamed.exists())

    print("home:", Path.home().is_dir(), "| cwd absolute:", Path.cwd().is_absolute())


if __name__ == "__main__":
    main()
