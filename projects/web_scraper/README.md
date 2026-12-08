# Web Scraper

Scrapes quotes, authors and tags from [quotes.toscrape.com](https://quotes.toscrape.com), a site made for scraping practice. Standard library only: `urllib` for HTTP and `html.parser` for parsing.

```
python scraper.py --pages 3 --out quotes.json
python scraper.py --tag love --out love.csv
```

Output from a run against the test fixtures served locally (`--url http://127.0.0.1:8765/`):

```
page 1: 2 quotes from http://127.0.0.1:8765/
page 2: 2 quotes from http://127.0.0.1:8765/page/2/
4 quotes
top authors: Albert Einstein (2), J.K. Rowling (1), Steve Martin (1)
top tags: change (1), deep-thoughts (1), thinking (1), world (1), abilities (1)
saved to quotes.csv
```

## Being a good citizen

- Reads `robots.txt` first and stops if the start URL is disallowed.
- Sends a `User-Agent` that names the project.
- Waits `--delay` seconds (default 1) between requests.
- Retries only server errors (5xx) and connection failures, with exponential back-off; 4xx errors fail immediately.
- Stops after `--pages` pages or when there is no "Next" link, and never visits a page twice.

Check a site's terms of use before scraping it, and prefer an official API when one exists.

## Tests

The tests never touch the real site. [fixtures/](fixtures/) holds pages with the same markup, served by a local `http.server` for the pagination and robots.txt tests, and a fake opener checks the retry logic.

```
pytest test_scraper.py
```
