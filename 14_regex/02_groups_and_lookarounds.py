"""Capturing groups, named groups, backreferences and lookarounds."""

import re

LOG_LINE = re.compile(
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) - \[(?P<date>[^\]]+)\] "
    r'"(?P<method>GET|POST) (?P<path>\S+)" (?P<status>\d{3})'
)


def main() -> None:
    m = re.search(r"(\w+)@(\w+)\.com", "contact: tony@stark.com")
    print(m.group(0), m.group(1), m.groups())

    line = '192.168.1.10 - [08/Dec/2026:10:15:32] "GET /index.html" 200'
    entry = LOG_LINE.match(line)
    print(entry.groupdict())

    # Backreference: the same separator twice
    for s in ("1234-5678-9012", "1234 5678 9012", "1234-5678 9012"):
        print(s, bool(re.fullmatch(r"\d{4}([- ])\d{4}\1\d{4}", s)))

    print(re.findall(r"\b(\w+) \1\b", "this is is a test test"))

    # Swap with groups in the replacement
    print(re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", "2026-12-08"))
    print(re.sub(r"(?P<first>\w+) (?P<last>\w+)", r"\g<last>, \g<first>", "Tony Stark"))

    # Lookahead and lookbehind match a position without consuming text
    print(re.findall(r"\d+(?= dollars)", "10 dollars, 20 euros, 30 dollars"))
    print(re.findall(r"(?<=\$)\d+", "cost: $45, tax: $5"))
    print(re.sub(r"\B(?=(\d{3})+(?!\d))", ",", "1234567890"))

    # Verbose patterns with comments
    phone = re.compile(
        r"""
        ^(\+91[-\s]?)?   # optional country code
        [6-9]\d{9}$      # 10 digits starting with 6-9
        """,
        re.VERBOSE,
    )
    print([bool(phone.match(p)) for p in ("9876543210", "+91 9876543210", "1234567890")])


if __name__ == "__main__":
    main()
