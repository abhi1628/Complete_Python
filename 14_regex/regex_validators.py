"""Fixed versions of the validators from regular_expressions.ipynb.

The notebook versions called re.match without checking the result, or matched
only the first character. These use fullmatch so the whole input is checked.
"""

import re

AADHAAR = re.compile(r"\d{4}([- /]?)\d{4}\1\d{4}")
PAN = re.compile(r"[A-Z]{5}\d{4}[A-Z]")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)*\.[A-Za-z]{2,}")
SPECIAL = "!@#$%^&*"


def is_valid_aadhaar(value: str) -> bool:
    """12 digits, optionally grouped 4-4-4 with the same separator."""
    return AADHAAR.fullmatch(value) is not None


def is_valid_pan(value: str) -> bool:
    """5 upper-case letters, 4 digits, 1 upper-case letter, e.g. ABCDE1234F."""
    return PAN.fullmatch(value) is not None


def is_valid_email(value: str) -> bool:
    return EMAIL.fullmatch(value) is not None


def password_problems(pwd: str) -> list[str]:
    """Return every rule the password breaks; an empty list means it is valid."""
    problems = []
    if len(pwd) < 8:
        problems.append("must be at least 8 characters")
    if not pwd[:1].isupper():
        problems.append("must start with an upper-case letter")
    if not re.search(r"\d", pwd):
        problems.append("must contain a digit")
    if not re.search(f"[{re.escape(SPECIAL)}]", pwd):
        problems.append(f"must contain one of {SPECIAL}")
    if re.search(rf"[^A-Za-z0-9{re.escape(SPECIAL)}]", pwd):
        problems.append("contains a character that is not allowed")
    return problems


def main() -> None:
    for value in ("1234-5678-9012", "1234 5678-9012", "123456789012", "1234-5678-901"):
        print(f"aadhaar {value!r:18}", is_valid_aadhaar(value))
    for value in ("ABCDE1234F", "abcde1234f", "ABCD1234FG"):
        print(f"pan {value!r:14}", is_valid_pan(value))
    for value in ("tony@stark.com", "a.b+tag@mail.co.in", "bad@", "x@y"):
        print(f"email {value!r:22}", is_valid_email(value))
    for value in ("Secret@123", "secret", "Secret 123!"):
        print(f"password {value!r:14}", password_problems(value) or "valid")


if __name__ == "__main__":
    main()
