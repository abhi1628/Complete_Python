# 14 Regular Expressions

Pattern matching on text with the `re` module.

## Key points

- Always use raw strings for patterns: `r"\d+"`.
- `re.search` finds the first match anywhere, `re.match` only at the start, and `re.fullmatch` requires the whole string to match. **For validation, use `fullmatch`**; `match` with a short pattern accepts anything that merely starts correctly.
- `findall` returns all matches (or groups), `finditer` yields match objects with positions, `sub` replaces, `split` splits.
- Classes: `\d` digit, `\w` word character, `\s` whitespace, `.` any character; uppercase versions negate. `[...]` is a custom set, `[^...]` its negation.
- Quantifiers `*`, `+`, `?`, `{m,n}` are greedy; add `?` for the shortest match.
- Anchors: `^` start, `$` end, `\b` word boundary. Groups: `(...)`, named `(?P<name>...)`, non-capturing `(?:...)`, back-reference `\1`.
- Lookarounds `(?=...)`, `(?!...)`, `(?<=...)` check context without consuming it.
- Compile patterns you reuse, and use `re.VERBOSE` to comment complex ones.

## Programs

| File | Covers |
| --- | --- |
| [regular_expressions.ipynb](regular_expressions.ipynb) | Original notebook: `sub`, `findall`, `search`, `split`, password, Aadhaar and PAN validation (validators fixed) |
| [01_regex_basics.py](01_regex_basics.py) | Core functions, classes, quantifiers, greedy vs lazy, flags |
| [02_groups_and_lookarounds.py](02_groups_and_lookarounds.py) | Groups, named groups, back-references, lookarounds, verbose patterns, log parsing |
| [regex_validators.py](regex_validators.py) | Aadhaar, PAN, email and password validators |
| [test_regex_validators.py](test_regex_validators.py) | pytest cases for the validators |
