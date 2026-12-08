# Projects

Small, complete programs that combine the topics in this repository. Each one is a single module with a command-line interface and its own pytest file, and none needs a network connection for its tests.

| Project | What it does | Topics used |
| --- | --- | --- |
| [todo_cli](todo_cli/) | Todo list with priorities, due dates and tags, stored in JSON | argparse, dataclasses, enums, JSON, atomic file writes |
| [expense_tracker](expense_tracker/) | Records spending in SQLite, monthly summaries against budgets, CSV export | sqlite3, Decimal, SQL aggregation, context managers |
| [web_scraper](web_scraper/) | Polite scraper for quotes.toscrape.com with pagination, robots.txt and retries | urllib, html.parser, robots.txt, back-off, CSV/JSON |
| [async_downloader](async_downloader/) | Downloads many files concurrently with retries and checksums | asyncio, httpx, semaphores, streaming, atomic writes |
| [xtea_cipher](xtea_cipher/) | XTEA block cipher with CBC mode, PKCS#7 padding and HMAC | bit operations, struct, hashlib, hmac |

Run all project tests from the repository root:

```
pytest projects
```
