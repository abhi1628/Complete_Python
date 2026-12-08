# 02 Strings

Text processing with `str`, string formatting, and the difference between text and bytes.

## Key points

- Strings are immutable sequences of Unicode code points. Methods like `upper()` and `replace()` return new strings.
- Indexing and slicing work as for lists: `s[0]`, `s[-1]`, `s[::-1]`.
- Use f-strings for formatting. The format mini-language after `:` controls width, alignment, precision, thousands separators and number bases: `f"{price:>10,.2f}"`.
- `"".join(parts)` is the efficient way to build a string from many pieces; repeated `+=` in a loop copies the string each time.
- `str` is text, `bytes` is raw data. Convert with `.encode("utf-8")` and `.decode("utf-8")`, and pass `encoding=` when opening files.
- `casefold()` is the correct way to compare text without case; `lower()` misses some languages.

## Programs

| File | Covers |
| --- | --- |
| [day3_strings_and_practice.ipynb](day3_strings_and_practice.ipynb) | Original Day 3 notebook: quotes, case methods, palindrome, digit sums, Fibonacci, removing duplicates |
| [string_methods_and_formatting.ipynb](string_methods_and_formatting.ipynb) | Original Day 8 notebook: string methods, `%`, `format()` and f-strings, padding, slicing |
| [01_string_basics.py](01_string_basics.py) | Indexing, slicing, immutability, case, searching, split/join, strip, comparison |
| [02_formatting.py](02_formatting.py) | f-strings, `format()`, `%`, format specs, `=` debugging, dates, aligned tables |
| [03_unicode_and_bytes.py](03_unicode_and_bytes.py) | Code points, encoding and decoding, error handlers, normalisation, `bytearray` |
| [04_string_programs.py](04_string_programs.py) | Palindrome, vowels, anagram, character frequency, Caesar cipher |
