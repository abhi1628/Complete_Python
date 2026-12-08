"""re basics: search, match, fullmatch, findall, finditer, sub, split."""

import re


def main() -> None:
    text = "Order 66 shipped on 2026-12-08, order 67 on 2026-12-09."

    print(re.search(r"\d+", text).group())  # first match anywhere
    print(re.match(r"\d+", text))  # only at the start, so None here
    print(bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", "2026-12-08")))  # whole string

    print(re.findall(r"\d", "a1b22"), re.findall(r"\d+", "a1b22"))
    for m in re.finditer(r"\d{4}-\d{2}-\d{2}", text):
        print("date", m.group(), "at", m.span())

    print(re.sub(r"\d+", "_", "a1b22c333"), re.sub(r"\D+", "_", "a1b22c333"))
    print(re.split(r"\s*,\s*", "a , b,c ,d"), re.split(r"\s", "My name is Spiderman", maxsplit=2))

    # Character classes and quantifiers
    print(re.findall(r"[aeiou]", "regular expression"))
    print(re.findall(r"colou?r", "color colour colr"))
    print(re.findall(r"\bM\w+", "I am Iron Man and Mark"))
    print(re.findall(r"^Bond|Bond$", "Bond. James Bond"))

    # Greedy vs lazy
    html = "<b>bold</b><i>italic</i>"
    print(re.findall(r"<.+>", html), re.findall(r"<.+?>", html))

    # Flags
    print(re.findall(r"python", "Python PYTHON python", flags=re.IGNORECASE))
    print(re.findall(r"^\w+", "first line\nsecond line", flags=re.MULTILINE))

    # Compile a pattern you reuse
    word = re.compile(r"\b\w{5,}\b")
    print(word.findall("Regular expressions are powerful tools"))


if __name__ == "__main__":
    main()
