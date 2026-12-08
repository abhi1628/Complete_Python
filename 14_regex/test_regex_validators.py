import pytest
from regex_validators import is_valid_aadhaar, is_valid_email, is_valid_pan, password_problems


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("1234-5678-9012", True),
        ("1234 5678 9012", True),
        ("1234/5678/9012", True),
        ("123456789012", True),
        ("1234-5678 9012", False),
        ("1234-5678-901", False),
        ("1234-5678-90123", False),
        ("abcd-5678-9012", False),
    ],
)
def test_aadhaar(value, expected):
    assert is_valid_aadhaar(value) is expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [("ABCDE1234F", True), ("abcde1234f", False), ("ABCD1234FG", False), ("ABCDE1234FX", False)],
)
def test_pan(value, expected):
    assert is_valid_pan(value) is expected


@pytest.mark.parametrize("value", ["tony@stark.com", "a.b+tag@mail.co.in"])
def test_valid_email(value):
    assert is_valid_email(value)


@pytest.mark.parametrize("value", ["bad@", "x@y", "@stark.com", "tony stark@x.com"])
def test_invalid_email(value):
    assert not is_valid_email(value)


def test_valid_password():
    assert password_problems("Secret@123") == []


def test_password_reports_every_problem():
    problems = password_problems("abc")
    assert len(problems) == 4


def test_password_rejects_spaces():
    assert "contains a character that is not allowed" in password_problems("Secret@123 ")
