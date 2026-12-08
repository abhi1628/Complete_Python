"""String exercises from the training sessions, as reusable functions."""

import string
from collections import Counter


def is_palindrome(text: str) -> bool:
    cleaned = [c.lower() for c in text if c.isalnum()]
    return cleaned == cleaned[::-1]


def count_vowels(text: str) -> int:
    return sum(1 for c in text.lower() if c in "aeiou")


def is_anagram(a: str, b: str) -> bool:
    return Counter(a.replace(" ", "").lower()) == Counter(b.replace(" ", "").lower())


def char_frequency(word: str) -> dict[str, int]:
    return dict(Counter(word))


def common_letters(a: str, b: str) -> list[str]:
    return sorted(set(a) & set(b))


def sum_numbers_in_text(text: str) -> int:
    return sum(int(tok) for tok in text.split() if tok.isdigit())


def even_length_words(text: str) -> list[str]:
    return [w for w in text.split() if len(w) % 2 == 0]


def caesar(text: str, shift: int) -> str:
    lower, upper = string.ascii_lowercase, string.ascii_uppercase
    k = shift % 26
    table = str.maketrans(lower + upper, lower[k:] + lower[:k] + upper[k:] + upper[:k])
    return text.translate(table)


def main() -> None:
    print(is_palindrome("A man, a plan, a canal: Panama"), is_palindrome("Python"))
    print("vowels:", count_vowels("Hello This is Python Programming Language."))
    print(is_anagram("listen", "silent"), is_anagram("Dormitory", "dirty room"))
    print(char_frequency("mississippi"))
    print(common_letters("python", "typhoon"))
    print(sum_numbers_in_text("Python was introduced in 1989 and released in 1991"))
    print(even_length_words("Hello This is Python Programming Language."))
    secret = caesar("Hello, World", 3)
    print(secret, "->", caesar(secret, -3))


if __name__ == "__main__":
    main()
