"""A command-line todo list stored in a JSON file.

    python todo.py add "Write README" --priority high --due 2026-12-10 --tag docs
    python todo.py list [--all] [--tag docs] [--sort due]
    python todo.py done 1
    python todo.py edit 1 --title "Write the README"
    python todo.py remove 1
    python todo.py clear          # delete completed tasks

The file defaults to ~/.todo.json; override with --file or TODO_FILE.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from dataclasses import asdict, dataclass, field
from datetime import date, datetime
from enum import IntEnum
from pathlib import Path


class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


@dataclass
class Task:
    id: int
    title: str
    priority: Priority = Priority.MEDIUM
    due: date | None = None
    tags: list[str] = field(default_factory=list)
    done: bool = False
    created: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))

    def to_json(self) -> dict:
        data = asdict(self)
        data["priority"] = self.priority.name.lower()
        data["due"] = self.due.isoformat() if self.due else None
        return data

    @classmethod
    def from_json(cls, data: dict) -> Task:
        data = dict(data)
        data["priority"] = Priority[data["priority"].upper()]
        data["due"] = date.fromisoformat(data["due"]) if data.get("due") else None
        return cls(**data)

    @property
    def overdue(self) -> bool:
        return bool(self.due and not self.done and self.due < date.today())


class TodoError(Exception):
    pass


class TodoStore:
    """Loads and saves tasks. Writes go to a temp file first, then replace the
    original, so a crash never leaves a half-written file."""

    def __init__(self, path: Path):
        self.path = path
        self.tasks: list[Task] = []
        if path.exists():
            try:
                raw = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                raise TodoError(f"{path} is not valid JSON: {exc}") from exc
            self.tasks = [Task.from_json(t) for t in raw.get("tasks", [])]

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = json.dumps({"tasks": [t.to_json() for t in self.tasks]}, indent=2)
        fd, tmp = tempfile.mkstemp(dir=self.path.parent, prefix=".todo-", suffix=".json")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(payload)
            os.replace(tmp, self.path)
        except BaseException:
            Path(tmp).unlink(missing_ok=True)
            raise

    def _next_id(self) -> int:
        return max((t.id for t in self.tasks), default=0) + 1

    def get(self, task_id: int) -> Task:
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise TodoError(f"no task with id {task_id}")

    def add(
        self, title: str, priority: Priority = Priority.MEDIUM, due: date | None = None, tags: list[str] | None = None
    ) -> Task:
        title = title.strip()
        if not title:
            raise TodoError("title cannot be empty")
        task = Task(self._next_id(), title, priority, due, sorted(set(tags or [])))
        self.tasks.append(task)
        return task

    def complete(self, task_id: int) -> Task:
        task = self.get(task_id)
        task.done = True
        return task

    def remove(self, task_id: int) -> Task:
        task = self.get(task_id)
        self.tasks.remove(task)
        return task

    def clear_done(self) -> int:
        before = len(self.tasks)
        self.tasks = [t for t in self.tasks if not t.done]
        return before - len(self.tasks)

    def query(self, include_done: bool = False, tag: str | None = None, sort: str = "id") -> list[Task]:
        tasks = [t for t in self.tasks if (include_done or not t.done) and (tag is None or tag in t.tags)]
        keys = {
            "id": lambda t: t.id,
            "priority": lambda t: (-t.priority, t.id),
            "due": lambda t: (t.due is None, t.due or date.max, t.id),
        }
        return sorted(tasks, key=keys[sort])


def format_task(task: Task) -> str:
    mark = "x" if task.done else " "
    due = f" due {task.due.isoformat()}" if task.due else ""
    flag = " OVERDUE" if task.overdue else ""
    tags = f" [{', '.join(task.tags)}]" if task.tags else ""
    return f"{task.id:>3} [{mark}] {task.title} ({task.priority.name.lower()}){due}{flag}{tags}"


def parse_date(text: str) -> date:
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"expected YYYY-MM-DD, got {text!r}") from None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="A small JSON-backed todo list.")
    parser.add_argument("--file", type=Path, default=Path(os.environ.get("TODO_FILE", Path.home() / ".todo.json")))
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add a task")
    add.add_argument("title")
    add.add_argument("--priority", choices=[p.name.lower() for p in Priority], default="medium")
    add.add_argument("--due", type=parse_date)
    add.add_argument("--tag", action="append", default=[], dest="tags")

    ls = sub.add_parser("list", help="list tasks")
    ls.add_argument("--all", action="store_true", help="include completed tasks")
    ls.add_argument("--tag")
    ls.add_argument("--sort", choices=["id", "priority", "due"], default="id")

    for name, text in (("done", "mark a task as done"), ("remove", "delete a task")):
        cmd = sub.add_parser(name, help=text)
        cmd.add_argument("id", type=int)

    edit = sub.add_parser("edit", help="change a task")
    edit.add_argument("id", type=int)
    edit.add_argument("--title")
    edit.add_argument("--priority", choices=[p.name.lower() for p in Priority])
    edit.add_argument("--due", type=parse_date)

    sub.add_parser("clear", help="delete completed tasks")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        store = TodoStore(args.file)
        if args.command == "add":
            task = store.add(args.title, Priority[args.priority.upper()], args.due, args.tags)
            print(f"added {format_task(task).lstrip()}")
        elif args.command == "list":
            tasks = store.query(args.all, args.tag, args.sort)
            print("\n".join(map(format_task, tasks)) if tasks else "nothing to do")
            return 0
        elif args.command == "done":
            print(f"completed {format_task(store.complete(args.id)).lstrip()}")
        elif args.command == "remove":
            print(f"removed {store.remove(args.id).title!r}")
        elif args.command == "edit":
            task = store.get(args.id)
            if args.title:
                task.title = args.title
            if args.priority:
                task.priority = Priority[args.priority.upper()]
            if args.due:
                task.due = args.due
            print(f"updated {format_task(task).lstrip()}")
        elif args.command == "clear":
            print(f"cleared {store.clear_done()} completed task(s)")
        store.save()
    except TodoError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
