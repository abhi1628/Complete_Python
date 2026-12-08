"""All HTTP traffic goes through httpx.MockTransport, so the tests run offline."""

import asyncio
import hashlib

import httpx
import pytest
from downloader import Job, download_all, filename_for, read_jobs, summarise

FILES = {
    "/a.txt": b"alpha" * 1000,
    "/b.bin": bytes(range(256)) * 4000,
    "/docs/a.txt": b"second a",
}


def make_transport(fail_first: dict[str, int] | None = None, delay: float = 0.0, tracker: dict | None = None):
    failures = dict(fail_first or {})

    async def handler(request: httpx.Request) -> httpx.Response:
        path = request.url.path
        if tracker is not None:
            tracker["active"] += 1
            tracker["peak"] = max(tracker["peak"], tracker["active"])
        try:
            await asyncio.sleep(delay)
            if failures.get(path, 0) > 0:
                failures[path] -= 1
                return httpx.Response(503)
            if path == "/timeout":
                raise httpx.ConnectTimeout("timed out", request=request)
            if path == "/redirect":
                return httpx.Response(302, headers={"Location": "/a.txt"})
            if path not in FILES:
                return httpx.Response(404)
            return httpx.Response(200, content=FILES[path])
        finally:
            if tracker is not None:
                tracker["active"] -= 1

    return httpx.MockTransport(handler)


def run(jobs, tmp_path, **kwargs):
    kwargs.setdefault("backoff", 0)
    return asyncio.run(download_all(jobs, tmp_path, transport=kwargs.pop("transport", make_transport()), **kwargs))


def test_downloads_files(tmp_path):
    results = run([Job("http://test/a.txt"), Job("http://test/b.bin")], tmp_path)
    assert all(r.ok for r in results)
    assert (tmp_path / "a.txt").read_bytes() == FILES["/a.txt"]
    assert (tmp_path / "b.bin").read_bytes() == FILES["/b.bin"]
    assert not list(tmp_path.glob("*.part"))


def test_duplicate_names_get_suffix(tmp_path):
    run([Job("http://test/a.txt"), Job("http://test/docs/a.txt")], tmp_path)
    assert sorted(p.name for p in tmp_path.iterdir()) == ["a-1.txt", "a.txt"]


def test_retries_server_errors(tmp_path):
    [result] = run([Job("http://test/a.txt")], tmp_path, transport=make_transport({"/a.txt": 2}), retries=3)
    assert result.ok and result.attempts == 3


def test_gives_up_after_retries(tmp_path):
    [result] = run([Job("http://test/a.txt")], tmp_path, transport=make_transport({"/a.txt": 5}), retries=2)
    assert not result.ok and result.error == "HTTP 503" and result.attempts == 2


def test_404_is_not_retried(tmp_path):
    [result] = run([Job("http://test/missing.txt")], tmp_path, retries=3)
    assert result.error == "HTTP 404" and result.attempts == 1


def test_timeouts_are_retried(tmp_path):
    [result] = run([Job("http://test/timeout")], tmp_path, retries=2)
    assert "ConnectTimeout" in result.error and result.attempts == 2


def test_follows_redirects(tmp_path):
    [result] = run([Job("http://test/redirect")], tmp_path)
    assert result.ok and result.size == len(FILES["/a.txt"])


def test_checksum_verification(tmp_path):
    good = hashlib.sha256(FILES["/a.txt"]).hexdigest()
    ok, bad = run([Job("http://test/a.txt", good), Job("http://test/b.bin", "0" * 64)], tmp_path)
    results = {r.url: r for r in (ok, bad)}
    assert results["http://test/a.txt"].ok
    assert "checksum mismatch" in results["http://test/b.bin"].error
    assert not (tmp_path / "b.bin").exists()


def test_concurrency_limit(tmp_path):
    tracker = {"active": 0, "peak": 0}
    jobs = [Job(f"http://test/a.txt?n={i}") for i in range(10)]
    run(jobs, tmp_path, transport=make_transport(delay=0.02, tracker=tracker), concurrency=3)
    assert tracker["peak"] == 3


def test_read_jobs():
    lines = ["# comment", "", "http://x/a.txt", "http://x/b.txt  ABC123  # with checksum"]
    assert read_jobs(lines) == [Job("http://x/a.txt"), Job("http://x/b.txt", "abc123")]


@pytest.mark.parametrize(
    ("url", "expected"),
    [("http://x/files/report%20v2.pdf", "report v2.pdf"), ("http://x/", "index.html")],
)
def test_filename_for(url, expected):
    assert filename_for(url, set()) == expected


def test_summary(tmp_path):
    results = run([Job("http://test/a.txt"), Job("http://test/nope")], tmp_path)
    text = summarise(results, 1.0)
    assert text.startswith("1/2 downloaded") and "HTTP 404" in text
