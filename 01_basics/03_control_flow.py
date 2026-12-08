"""if/elif/else, conditional expressions, loops with else, and match."""


def classify(n: int) -> str:
    if n < 0:
        return "negative"
    elif n == 0:
        return "zero"
    return "even" if n % 2 == 0 else "odd"


def is_leap(year: int) -> bool:
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def http_status(code: int) -> str:
    match code:
        case 200 | 201:
            return "success"
        case 404:
            return "not found"
        case c if 500 <= c < 600:
            return "server error"
        case _:
            return "other"


def main() -> None:
    for n in (-3, 0, 7, 10):
        print(n, "->", classify(n))

    for year in (1900, 2000, 2024, 2026):
        print(year, "leap" if is_leap(year) else "not leap")

    print("primes below 30:", [n for n in range(30) if is_prime(n)])

    # for/else: else runs when the loop was not stopped by break
    target = 7
    for value in [1, 3, 5]:
        if value == target:
            print("found", target)
            break
    else:
        print(target, "not found")

    # while with a counter
    countdown = 3
    while countdown:
        print("countdown", countdown)
        countdown -= 1

    # range(start, stop, step): stop is excluded
    print(list(range(10, 0, -3)))

    # enumerate and zip
    for i, lang in enumerate(["Python", "Rust", "Go"], start=1):
        print(i, lang)
    for name, score in zip(["a", "b"], [90, 85], strict=True):
        print(name, score)

    for code in (200, 404, 503, 302):
        print(code, http_status(code))


if __name__ == "__main__":
    main()
