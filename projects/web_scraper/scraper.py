"""A polite, dependency-free scraper for https://quotes.toscrape.com,
a site built for scraping practice.

    python scraper.py --pages 3 --out quotes.json
    python scraper.py --tag love --out love.csv

It checks robots.txt, identifies itself, waits between requests, retries
transient failures and follows the "Next" link until it runs out of pages.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
import urllib.error
import urllib.request
import urllib.robotparser
from collections import Counter
from dataclasses import asdict, dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

BASE_URL = "https://quotes.toscrape.com/"
USER_AGENT = "python-training-scraper/1.0 (+https://github.com/abhi1628/Python_Training)"


@dataclass
class Quote:
    text: str
    author: str
    tags: list[str] = field(default_factory=list)


class QuotesParser(HTMLParser):
    """Collects quotes and the next-page link from one page.

    Expected markup:
        <div class="quote">
          <span class="text">"..."</span>
          <small class="author">Name</small>
          <div class="tags"><a class="tag" href="...">tag</a> ...</div>
        </div>
        <li class="next"><a href="/page/2/">Next</a></li>
    """

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.quotes: list[Quote] = []
        self.next_href: str | None = None
        self._current: Quote | None = None
        self._field: str | None = None
        self._in_next = False
        self._buffer: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        classes = (dict(attrs).get("class") or "").split()
        if tag == "div" and "quote" in classes:
            self._current = Quote(text="", author="")
        elif self._current is not None and (
            (tag == "span" and "text" in classes)
            or (tag == "small" and "author" in classes)
            or (tag == "a" and "tag" in classes)
        ):
            self._field = {"span": "text", "small": "author", "a": "tag"}[tag]
            self._buffer = []
        elif tag == "li" and "next" in classes:
            self._in_next = True
        elif tag == "a" and self._in_next:
            self.next_href = dict(attrs).get("href")

    def handle_data(self, data: str) -> None:
        if self._field:
            self._buffer.append(data)

    def handle_endtag(self, tag: str) -> None:
        if self._field and tag in ("span", "small", "a"):
            value = " ".join("".join(self._buffer).split())
            if self._field == "text":
                self._current.text = value.strip('“”"')
            elif self._field == "author":
                self._current.author = value
            else:
                self._current.tags.append(value)
            self._field = None
        elif tag == "div" and self._current is not None and self._field is None and self._current.author:
            self.quotes.append(self._current)
            self._current = None
        elif tag == "li":
            self._in_next = False


def parse_page(html: str) -> tuple[list[Quote], str | None]:
    parser = QuotesParser()
    parser.feed(html)
    parser.close()
    return parser.quotes, parser.next_href


class Fetcher:
    def __init__(self, delay: float = 1.0, retries: int = 3, timeout: float = 10.0, opener=None):
        self.delay = delay
        self.retries = retries
        self.timeout = timeout
        self.open = opener or urllib.request.urlopen
        self._last_request = 0.0

    def get(self, url: str) -> str:
        for attempt in range(1, self.retries + 1):
            wait = self.delay - (time.monotonic() - self._last_request)
            if wait > 0:
                time.sleep(wait)
            self._last_request = time.monotonic()
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            try:
                with self.open(request, timeout=self.timeout) as response:
                    charset = response.headers.get_content_charset() or "utf-8"
                    return response.read().decode(charset, errors="replace")
            except urllib.error.HTTPError as exc:
                if exc.code < 500 or attempt == self.retries:
                    raise
            except urllib.error.URLError:
                if attempt == self.retries:
                    raise
            time.sleep(self.delay * 2**attempt)  # exponential back-off before retrying
        raise RuntimeError("unreachable")


def allowed_by_robots(base_url: str, fetcher: Fetcher) -> bool:
    robots = urllib.robotparser.RobotFileParser()
    try:
        robots.parse(fetcher.get(urljoin(base_url, "/robots.txt")).splitlines())
    except urllib.error.HTTPError as exc:
        return exc.code in (404, 410)  # no robots.txt means no restrictions
    return robots.can_fetch(USER_AGENT, base_url)


def scrape(start_url: str, fetcher: Fetcher, max_pages: int = 10) -> list[Quote]:
    quotes: list[Quote] = []
    url: str | None = start_url
    seen: set[str] = set()
    while url and url not in seen and len(seen) < max_pages:
        seen.add(url)
        page_quotes, next_href = parse_page(fetcher.get(url))
        quotes.extend(page_quotes)
        print(f"page {len(seen)}: {len(page_quotes)} quotes from {url}", file=sys.stderr)
        url = urljoin(url, next_href) if next_href else None
    return quotes


def save(quotes: list[Quote], path: Path) -> None:
    if path.suffix == ".csv":
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["text", "author", "tags"])
            writer.writerows([q.text, q.author, ";".join(q.tags)] for q in quotes)
    else:
        path.write_text(json.dumps([asdict(q) for q in quotes], indent=2, ensure_ascii=False), encoding="utf-8")


def report(quotes: list[Quote]) -> str:
    authors = Counter(q.author for q in quotes).most_common(3)
    tags = Counter(t for q in quotes for t in q.tags).most_common(5)
    lines = [f"{len(quotes)} quotes"]
    lines.append("top authors: " + ", ".join(f"{a} ({n})" for a, n in authors))
    lines.append("top tags: " + ", ".join(f"{t} ({n})" for t, n in tags))
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--url", default=BASE_URL, help="start page (default: %(default)s)")
    parser.add_argument("--pages", type=int, default=10)
    parser.add_argument("--tag", help="scrape only quotes with this tag")
    parser.add_argument("--delay", type=float, default=1.0, help="seconds between requests")
    parser.add_argument("--out", type=Path, default=Path("quotes.json"), help=".json or .csv")
    args = parser.parse_args(argv)

    fetcher = Fetcher(delay=args.delay)
    start = urljoin(args.url, f"/tag/{args.tag}/") if args.tag else args.url
    try:
        if not allowed_by_robots(start, fetcher):
            print("robots.txt does not allow this URL", file=sys.stderr)
            return 1
        quotes = scrape(start, fetcher, args.pages)
    except urllib.error.URLError as exc:
        print(f"request failed: {exc}", file=sys.stderr)
        return 1
    save(quotes, args.out)
    print(report(quotes))
    print(f"saved to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
