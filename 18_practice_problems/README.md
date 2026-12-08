# 18 Practice Problems

Interview-style problems from the training, rewritten as tested functions.

The notebook keeps the original step-by-step versions. [problems.py](problems.py) has corrected, reusable implementations, and [test_problems.py](test_problems.py) covers the edge cases that the first versions missed (0, 1, negative numbers, numbers with more than three digits).

| Problem | Function |
| --- | --- |
| LCM and HCF | `lcm`, `hcf` (Euclid's algorithm) |
| Prime check and primes up to n | `is_prime`, `primes_up_to` (sieve of Eratosthenes) |
| Count digits, digital root | `count_digits`, `digital_root` |
| Armstrong, perfect and gapful numbers | `is_armstrong`, `is_perfect`, `is_gapful` |
| Anagram | `is_anagram` |
| Duplicates and missing numbers | `duplicates`, `missing_numbers` |
| Two sum | `two_sum` (one pass with a dict) |
| Balanced brackets | `is_balanced` (stack) |
| Binary search | `binary_search` |
| First non-repeating character | `first_non_repeating` |
| Rotate a list | `rotate` |

| File | Covers |
| --- | --- |
| [interview_questions.ipynb](interview_questions.ipynb) | Original notebook (bugs fixed, see the main README) |
| [problems.py](problems.py) | All problems as functions; run it for a demo |
| [test_problems.py](test_problems.py) | pytest cases |
