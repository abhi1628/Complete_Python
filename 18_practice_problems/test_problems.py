import pytest
from problems import (
    binary_search,
    count_digits,
    digital_root,
    duplicates,
    first_non_repeating,
    hcf,
    is_anagram,
    is_armstrong,
    is_balanced,
    is_gapful,
    is_perfect,
    is_prime,
    lcm,
    missing_numbers,
    primes_up_to,
    rotate,
    two_sum,
)


@pytest.mark.parametrize(("a", "b", "l", "h"), [(4, 6, 12, 2), (21, 6, 42, 3), (7, 13, 91, 1), (0, 5, 0, 5)])
def test_lcm_hcf(a, b, l, h):
    assert lcm(a, b) == l
    assert hcf(a, b) == h


def test_is_prime_edge_cases():
    assert [n for n in range(-3, 20) if is_prime(n)] == [2, 3, 5, 7, 11, 13, 17, 19]


def test_sieve_matches_is_prime():
    assert primes_up_to(500) == [n for n in range(501) if is_prime(n)]
    assert primes_up_to(1) == []


@pytest.mark.parametrize(("n", "expected"), [(0, 1), (7, 1), (-120, 3), (98765, 5)])
def test_count_digits(n, expected):
    assert count_digits(n) == expected


@pytest.mark.parametrize(("n", "expected"), [(0, 0), (9, 9), (18, 9), (9875, 2), (12345, 6)])
def test_digital_root(n, expected):
    assert digital_root(n) == expected


def test_armstrong_uses_number_of_digits():
    assert is_armstrong(153)
    assert is_armstrong(9474)  # 4 digits: the cube-only version missed this
    assert not is_armstrong(10)


def test_perfect_numbers():
    assert [n for n in range(10000) if is_perfect(n)] == [6, 28, 496, 8128]


def test_gapful():
    assert is_gapful(583)  # 583 % 53 == 0
    assert not is_gapful(584)
    assert not is_gapful(55)  # fewer than 3 digits


def test_anagram():
    assert is_anagram("Listen", "Silent")
    assert not is_anagram("abc", "abd")


def test_duplicates_counts_values_not_indexes():
    assert duplicates([1, 2, 3, 4, 5, 6, 2, 3, 6]) == [2, 3, 6]


def test_missing_numbers():
    assert missing_numbers([1, 2, 3, 5, 6, 8, 9, 10]) == [4, 7]
    assert missing_numbers([]) == []


def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([1, 2], 10) is None


@pytest.mark.parametrize(("text", "ok"), [("", True), ("{[()]}", True), ("([)]", False), ("((", False), (")", False)])
def test_balanced(text, ok):
    assert is_balanced(text) is ok


def test_binary_search():
    nums = list(range(0, 100, 3))
    assert all(binary_search(nums, n) == i for i, n in enumerate(nums))
    assert binary_search(nums, 4) == -1
    assert binary_search([], 1) == -1


def test_first_non_repeating():
    assert first_non_repeating("swiss") == "w"
    assert first_non_repeating("aabb") is None


def test_rotate():
    assert rotate([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert rotate([1, 2, 3], 3) == [1, 2, 3]
    assert rotate([], 4) == []
