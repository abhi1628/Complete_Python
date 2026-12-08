# 11 File I/O

Reading and writing text, structured and binary files.

## Key points

- Open files with `with open(path, mode, encoding="utf-8") as f:` so they are always closed. Before 3.15 the default encoding depends on the operating system, so pass it explicitly.
- Modes: `r` read, `w` write (truncates), `a` append, `x` create (fails if the file exists), `b` binary, `+` read and write.
- Iterate over a file object to read it line by line without loading it into memory.
- `pathlib.Path` replaces most of `os.path`: `/` joins paths, and `read_text`, `write_text`, `glob`, `rglob`, `exists` and `stat` are methods.
- Use the `csv` module rather than splitting on commas (quoted fields contain commas), and open CSV files with `newline=""`.
- `json` converts between Python objects and JSON text; use `default=` for types it does not know.
- Binary files hold bytes. `struct` packs numbers into fixed binary layouts; `hashlib` computes checksums.

## Programs

| File | Covers |
| --- | --- |
| [01_text_files.py](01_text_files.py) | Write, append, read, line iteration, `seek`/`tell`, file modes and errors |
| [02_pathlib.py](02_pathlib.py) | Building paths, path parts, globbing, rename and delete |
| [03_csv_and_json.py](03_csv_and_json.py) | `DictWriter`/`DictReader`, aggregating rows, JSON round trip |
| [04_binary_files.py](04_binary_files.py) | Fixed-size binary records with `struct`, SHA-256 checksums |
