"""Concurrent file downloader built on asyncio and httpx.

    python downloader.py urls.txt --out downloads --concurrency 5
    python downloader.py https://www.python.org/static/img/python-logo.png

Features: a cap on concurrent requests, retries with exponential back-off
for timeouts and 5xx responses, streaming to disk (large files never sit in
memory), atomic writes through a .part file, optional SHA-256 checks, and a
summary at the end.
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlparse

import httpx

RETRYABLE_STATUS = {429, 500, 502, 503, 504}


@dataclass
class Job:
    url: str
    sha256: str | None = None


@dataclass
class Result:
    url: str
    path: Path | None = None
    size: int = 0
    attempts: int = 0
    seconds: float = 0.0
    error: str | None = None

    @property
    def ok(self) -> bool:
        return self.error is None


def filename_for(url: str, taken: set[str]) -> str:
    """Last path segment of the URL, made unique within this run."""
    name = unquote(Path(urlparse(url).path).name) or "index.html"
    stem, suffix = Path(name).stem, Path(name).suffix
    candidate, n = name, 1
    while candidate in taken:
        candidate = f"{stem}-{n}{suffix}"
        n += 1
    taken.add(candidate)
    return candidate


def read_jobs(lines: list[str]) -> list[Job]:
    """One URL per line, optionally followed by an expected SHA-256. # starts a comment."""
    jobs = []
    for line in lines:
        line = line.split("#", 1)[0].strip()
        if line:
            url, *rest = line.split()
            jobs.append(Job(url, rest[0].lower() if rest else None))
    return jobs


class Downloader:
    def __init__(
        self,
        client: httpx.AsyncClient,
        out_dir: Path,
        concurrency: int = 5,
        retries: int = 3,
        backoff: float = 0.5,
    ):
        self.client = client
        self.out_dir = out_dir
        self.semaphore = asyncio.Semaphore(concurrency)
        self.retries = retries
        self.backoff = backoff
        self._names: set[str] = set()

    async def fetch(self, job: Job) -> Result:
        result = Result(job.url)
        target = self.out_dir / filename_for(job.url, self._names)
        start = time.perf_counter()
        async with self.semaphore:
            for attempt in range(1, self.retries + 1):
                result.attempts = attempt
                try:
                    result.size = await self._stream_to(job, target)
                    result.path, result.error = target, None
                    break
                except httpx.HTTPStatusError as exc:
                    result.error = f"HTTP {exc.response.status_code}"
                    if exc.response.status_code not in RETRYABLE_STATUS:
                        break
                except (httpx.TransportError, httpx.TimeoutException) as exc:
                    result.error = f"{type(exc).__name__}: {exc}"
                except ValueError as exc:  # checksum mismatch: retrying will not help
                    result.error = str(exc)
                    break
                if attempt < self.retries:
                    await asyncio.sleep(self.backoff * 2 ** (attempt - 1))
        result.seconds = time.perf_counter() - start
        return result

    async def _stream_to(self, job: Job, target: Path) -> int:
        partial = target.with_name(target.name + ".part")
        digest, size = hashlib.sha256(), 0
        try:
            async with self.client.stream("GET", job.url, follow_redirects=True) as response:
                response.raise_for_status()
                with open(partial, "wb") as f:
                    async for chunk in response.aiter_bytes(64 * 1024):
                        f.write(chunk)
                        digest.update(chunk)
                        size += len(chunk)
            if job.sha256 and digest.hexdigest() != job.sha256:
                raise ValueError(f"checksum mismatch: got {digest.hexdigest()[:12]}...")
            partial.replace(target)
            return size
        finally:
            partial.unlink(missing_ok=True)

    async def run(self, jobs: list[Job]) -> list[Result]:
        self.out_dir.mkdir(parents=True, exist_ok=True)
        tasks = [asyncio.create_task(self.fetch(job)) for job in jobs]
        results = []
        for done in asyncio.as_completed(tasks):
            result = await done
            status = f"{result.size:>10,} bytes" if result.ok else f"FAILED ({result.error})"
            print(f"{status}  {result.url}", file=sys.stderr)
            results.append(result)
        return results


def summarise(results: list[Result], elapsed: float) -> str:
    ok = [r for r in results if r.ok]
    total = sum(r.size for r in ok)
    lines = [f"{len(ok)}/{len(results)} downloaded, {total:,} bytes in {elapsed:.2f} s"]
    lines += [
        f"  failed: {r.url} ({r.error}, {r.attempts} attempt{'s' if r.attempts != 1 else ''})"
        for r in results
        if not r.ok
    ]
    return "\n".join(lines)


async def download_all(
    jobs: list[Job],
    out_dir: Path,
    concurrency: int = 5,
    retries: int = 3,
    timeout: float = 30.0,
    transport: httpx.AsyncBaseTransport | None = None,
    backoff: float = 0.5,
) -> list[Result]:
    limits = httpx.Limits(max_connections=concurrency)
    headers = {"User-Agent": "python-training-downloader/1.0"}
    async with httpx.AsyncClient(timeout=timeout, limits=limits, headers=headers, transport=transport) as client:
        return await Downloader(client, out_dir, concurrency, retries, backoff).run(jobs)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Download many files concurrently.")
    parser.add_argument("sources", nargs="+", help="URLs, or a text file with one URL per line")
    parser.add_argument("--out", type=Path, default=Path("downloads"))
    parser.add_argument("--concurrency", type=int, default=5)
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("--timeout", type=float, default=30.0)
    args = parser.parse_args(argv)

    lines = []
    for source in args.sources:
        path = Path(source)
        lines += path.read_text(encoding="utf-8").splitlines() if path.is_file() else [source]
    jobs = read_jobs(lines)
    if not jobs:
        parser.error("no URLs given")

    start = time.perf_counter()
    results = asyncio.run(download_all(jobs, args.out, args.concurrency, args.retries, args.timeout))
    print(summarise(results, time.perf_counter() - start))
    return 0 if all(r.ok for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
