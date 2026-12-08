# Todo CLI

A command-line todo list stored in a JSON file. Standard library only.

```
python todo.py add "Write README" --priority high --due 2026-12-10 --tag docs
python todo.py add "Buy milk" --due 2026-12-01
python todo.py done 2
python todo.py list --all --sort priority
```

```
added 1 [ ] Write README (high) due 2026-12-10 [docs]
added 2 [ ] Buy milk (medium) due 2026-12-01 OVERDUE
completed 2 [x] Buy milk (medium) due 2026-12-01
  1 [ ] Write README (high) due 2026-12-10 [docs]
  2 [x] Buy milk (medium) due 2026-12-01
```

Other commands: `edit ID --title/--priority/--due`, `remove ID`, `clear` (delete completed tasks), `list --tag TAG --sort id|priority|due`.

Tasks are saved to `~/.todo.json`. Use `--file PATH` or the `TODO_FILE` environment variable to keep a list per project.

## Design notes

- `Task` is a dataclass and `Priority` an `IntEnum`, so sorting by priority is plain comparison.
- `TodoStore` writes to a temporary file and then `os.replace`s the original, so an interrupted save never leaves a corrupt file.
- IDs are never reused after a task is removed.
- `main(argv)` takes the argument list, which lets the tests drive the real CLI and check exit codes.

```
pytest test_todo.py
```
