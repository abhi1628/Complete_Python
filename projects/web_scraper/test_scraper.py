"""Tests run offline: pages come from fixtures/ through a local HTTP server
or a fake opener, never from the real site."""

import io
import json
import threading
import urllib.error
from email.message import Message
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest
from scraper import Fetcher, allowed_by_robots, parse_page, report, save, scrape

FIXTURES = Path(__file__).parent / "fixtures"


class SiteHandler(SimpleHTTPRequestHandler):
    """Serves / and /page/2/ from the fixtures folder, plus a robots.txt."""

    routes = {"/": "page1.html", "/page/2/": "page2.html"}

    def do_GET(self):
        if self.path == "/robots.txt":
            body = b"User-agent: *\nDisallow: /private/\n"
        elif self.path in self.routes:
            body = (FIXTURES / self.routes[self.path]).read_bytes()
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


@pytest.fixture
def site():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SiteHandler, directory=str(FIXTURES)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_address[1]}/"
    server.shutdown()


def test_parse_page_extracts_quotes_and_next_link():
    quotes, next_href = parse_page((FIXTURES / "page1.html").read_text(encoding="utf-8"))
    assert len(quotes) == 2
    assert quotes[0].text.startswith("The world as we have created it")
    assert not quotes[0].text.startswith("“")
    assert quotes[0].author == "Albert Einstein"
    assert quotes[0].tags == ["change", "deep-thoughts", "thinking", "world"]
    assert next_href == "/page/2/"


def test_last_page_has_no_next_link():
    _, next_href = parse_page((FIXTURES / "page2.html").read_text(encoding="utf-8"))
    assert next_href is None


def test_scrape_follows_pagination(site):
    quotes = scrape(site, Fetcher(delay=0))
    assert [q.author for q in quotes] == ["Albert Einstein", "J.K. Rowling", "Albert Einstein", "Steve Martin"]


def test_max_pages_is_respected(site):
    assert len(scrape(site, Fetcher(delay=0), max_pages=1)) == 2


def test_robots_txt(site):
    fetcher = Fetcher(delay=0)
    assert allowed_by_robots(site, fetcher)
    assert not allowed_by_robots(site + "private/page", fetcher)


def test_save_json_and_csv(tmp_path):
    quotes, _ = parse_page((FIXTURES / "page1.html").read_text(encoding="utf-8"))
    save(quotes, tmp_path / "q.json")
    save(quotes, tmp_path / "q.csv")
    assert json.loads((tmp_path / "q.json").read_text(encoding="utf-8"))[1]["author"] == "J.K. Rowling"
    assert "change;deep-thoughts;thinking;world" in (tmp_path / "q.csv").read_text(encoding="utf-8")


def test_report():
    quotes, _ = parse_page((FIXTURES / "page1.html").read_text(encoding="utf-8"))
    assert report(quotes).splitlines()[0] == "2 quotes"


class FakeResponse(io.BytesIO):
    def __init__(self, body: bytes):
        super().__init__(body)
        self.headers = Message()
        self.headers["Content-Type"] = "text/html; charset=utf-8"


def test_retries_server_errors_then_succeeds():
    calls = []

    def opener(request, timeout):
        calls.append(request.full_url)
        if len(calls) < 3:
            raise urllib.error.HTTPError(request.full_url, 503, "busy", Message(), None)
        return FakeResponse(b"ok")

    assert Fetcher(delay=0, retries=3, opener=opener).get("http://x/") == "ok"
    assert len(calls) == 3


def test_client_errors_are_not_retried():
    calls = []

    def opener(request, timeout):
        calls.append(1)
        raise urllib.error.HTTPError(request.full_url, 404, "missing", Message(), None)

    with pytest.raises(urllib.error.HTTPError):
        Fetcher(delay=0, opener=opener).get("http://x/")
    assert len(calls) == 1


def test_user_agent_is_sent():
    seen = {}

    def opener(request, timeout):
        seen.update(request.headers)
        return FakeResponse(b"")

    Fetcher(delay=0, opener=opener).get("http://x/")
    assert seen["User-agent"].startswith("complete-python-scraper")
