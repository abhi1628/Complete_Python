import json
from datetime import date, timedelta

import pytest
from todo import Priority, TodoError, TodoStore, format_task, main


@pytest.fixture
def path(tmp_path):
    return tmp_path / "todo.json"


def run(path, *args):
    return main(["--file", str(path), *args])


def test_add_and_list(path, capsys):
    assert run(path, "add", "Write README", "--priority", "high", "--tag", "docs") == 0
    assert run(path, "add", "Fix bug") == 0
    capsys.readouterr()
    run(path, "list")
    out = capsys.readouterr().out
    assert "1 [ ] Write README (high) [docs]" in out
    assert "2 [ ] Fix bug (medium)" in out


def test_data_survives_reload(path):
    store = TodoStore(path)
    store.add("a", Priority.LOW, date(2026, 1, 2), ["x", "x", "y"])
    store.save()
    task = TodoStore(path).get(1)
    assert (task.title, task.priority, task.due, task.tags) == ("a", Priority.LOW, date(2026, 1, 2), ["x", "y"])


def test_saved_file_is_readable_json(path):
    run(path, "add", "a")
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["tasks"][0]["priority"] == "medium"


def test_done_hides_task_unless_all(path, capsys):
    run(path, "add", "a")
    run(path, "done", "1")
    capsys.readouterr()
    run(path, "list")
    assert "nothing to do" in capsys.readouterr().out
    run(path, "list", "--all")
    assert "[x] a" in capsys.readouterr().out


def test_ids_are_not_reused_after_removal(path):
    store = TodoStore(path)
    store.add("a")
    store.add("b")
    store.remove(1)
    assert store.add("c").id == 3


def test_clear_done(path):
    store = TodoStore(path)
    for title in "abc":
        store.add(title)
    store.complete(1)
    store.complete(3)
    assert store.clear_done() == 2
    assert [t.title for t in store.tasks] == ["b"]


def test_sorting_and_tag_filter(path):
    store = TodoStore(path)
    store.add("low", Priority.LOW, date(2026, 1, 1), ["home"])
    store.add("high", Priority.HIGH, None, ["work"])
    store.add("mid", Priority.MEDIUM, date(2025, 1, 1), ["work"])
    assert [t.title for t in store.query(sort="priority")] == ["high", "mid", "low"]
    assert [t.title for t in store.query(sort="due")] == ["mid", "low", "high"]
    assert [t.title for t in store.query(tag="work")] == ["high", "mid"]


def test_overdue_flag(path):
    store = TodoStore(path)
    task = store.add("late", due=date.today() - timedelta(days=1))
    assert "OVERDUE" in format_task(task)
    store.complete(task.id)
    assert "OVERDUE" not in format_task(task)


def test_edit(path, capsys):
    run(path, "add", "draft")
    run(path, "edit", "1", "--title", "final", "--priority", "low", "--due", "2026-12-31")
    task = TodoStore(path).get(1)
    assert (task.title, task.priority, task.due) == ("final", Priority.LOW, date(2026, 12, 31))


def test_unknown_id_returns_error(path, capsys):
    assert run(path, "done", "42") == 1
    assert "no task with id 42" in capsys.readouterr().err


def test_empty_title_rejected(path):
    with pytest.raises(TodoError):
        TodoStore(path).add("   ")


def test_bad_date_is_rejected_by_argparse(path):
    with pytest.raises(SystemExit):
        run(path, "add", "x", "--due", "tomorrow")


def test_corrupt_file_gives_clear_error(path, capsys):
    path.write_text("{not json", encoding="utf-8")
    assert run(path, "list") == 1
    assert "not valid JSON" in capsys.readouterr().err
