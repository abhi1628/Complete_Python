"""Interview and practice problems from the training, as tested functions.

Several notebook versions had edge-case bugs (see the README); these are the
corrected implementations.
"""

from __future__ import annotations

import math
from collections import Counter


def lcm(a: int, b: int) -> int:
    return abs(a * b) // math.gcd(a, b) if a and b else 0


def hcf(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return abs(a)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % i for i in range(3, math.isqrt(n) + 1, 2))


def primes_up_to(limit: int) -> list[int]:
    """Sieve of Eratosthenes."""
    if limit < 2:
        return []
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i, flag in enumerate(sieve) if flag]


def count_digits(n: int) -> int:
    return len(str(abs(n)))


def digital_root(n: int) -> int:
    """Repeatedly add digits until one digit remains."""
    n = abs(n)
    return 0 if n == 0 else 1 + (n - 1) % 9


def is_armstrong(n: int) -> bool:
    digits = [int(d) for d in str(n)]
    return n >= 0 and sum(d ** len(digits) for d in digits) == n


def is_perfect(n: int) -> bool:
    if n < 2:
        return False
    total = 1
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            total += i + (n // i if i != n // i else 0)
    return total == n


def is_gapful(n: int) -> bool:
    s = str(n)
    return n >= 100 and n % int(s[0] + s[-1]) == 0


def is_anagram(a: str, b: str) -> bool:
    return Counter(a.lower().replace(" ", "")) == Counter(b.lower().replace(" ", ""))


def duplicates(items: list) -> list:
    counts = Counter(items)
    return [x for x in counts if counts[x] > 1]


def missing_numbers(sorted_nums: list[int]) -> list[int]:
    if not sorted_nums:
        return []
    present = set(sorted_nums)
    return [n for n in range(sorted_nums[0], sorted_nums[-1]) if n not in present]


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return seen[target - n], i
        seen[n] = i
    return None


def is_balanced(text: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


def binary_search(sorted_nums: list[int], target: int) -> int:
    lo, hi = 0, len(sorted_nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if sorted_nums[mid] == target:
            return mid
        if sorted_nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def first_non_repeating(text: str) -> str | None:
    counts = Counter(text)
    return next((c for c in text if counts[c] == 1), None)


def rotate(nums: list, k: int) -> list:
    if not nums:
        return []
    k %= len(nums)
    return nums[-k:] + nums[:-k]


def main() -> None:
    print("lcm(4, 6) =", lcm(4, 6), "| hcf(48, 18) =", hcf(48, 18))
    print("primes up to 50:", primes_up_to(50))
    print("armstrong below 10000:", [n for n in range(10000) if is_armstrong(n)])
    print("perfect below 10000:", [n for n in range(10000) if is_perfect(n)])
    print("gapful 100-130:", [n for n in range(100, 131) if is_gapful(n)])
    print("digital_root(9875) =", digital_root(9875), "| count_digits(0) =", count_digits(0))
    print("two_sum([2, 7, 11, 15], 9) =", two_sum([2, 7, 11, 15], 9))
    print("balanced:", is_balanced("{[()]}"), is_balanced("([)]"))
    print("first non-repeating in 'swiss':", first_non_repeating("swiss"))


if __name__ == "__main__":
    main()
