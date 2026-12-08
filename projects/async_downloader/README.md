# Async Downloader

Downloads many files at once with `asyncio` and [httpx](https://www.python-httpx.org/).

```
pip install httpx
python downloader.py https://example.com/a.zip https://example.com/b.pdf --out downloads
python downloader.py urls.txt --concurrency 10 --retries 5
```

`urls.txt` holds one URL per line, optionally followed by the expected SHA-256 of the file. Lines starting with `#` are ignored:

```
# release files
https://example.com/app-1.2.tar.gz  3f2a...c91e
https://example.com/notes.txt
```

Output from a run against a local `python -m http.server`:

```
FAILED (HTTP 404)  http://127.0.0.1:8766/missing.txt
         6 bytes  http://127.0.0.1:8766/notes.txt
 2,000,000 bytes  http://127.0.0.1:8766/data.bin
2/3 downloaded, 2,000,006 bytes in 0.05 s
  failed: http://127.0.0.1:8766/missing.txt (HTTP 404, 1 attempt)
```

The exit code is 0 only when every download succeeded.

## Design notes

- An `asyncio.Semaphore` caps the number of downloads in flight, and the httpx connection pool is sized to match.
- Bodies are streamed to disk in 64 KB chunks, so file size does not affect memory use.
- Each file is written to `name.part` and renamed only after it is complete and its checksum matches, so a failed download never leaves a truncated file behind.
- Timeouts, connection errors, 429 and 5xx responses are retried with exponential back-off; other 4xx responses and checksum mismatches are not.
- Duplicate file names get a numeric suffix instead of overwriting each other.

## Tests

`httpx.MockTransport` replaces the network, so the tests cover retries, redirects, timeouts, checksums and the concurrency limit without any server.

```
pytest test_downloader.py
```
