"""Classic beginner programs from the training sessions, written as functions."""


def factorial(n: int) -> int:
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci(count: int, a: int = 0, b: int = 1) -> list[int]:
    series = []
    for _ in range(count):
        series.append(a)
        a, b = b, a + b
    return series


def sum_of_digits(n: int) -> int:
    n, total = abs(n), 0
    while n:
        total += n % 10
        n //= 10
    return total


def multiplication_steps(a: int, b: int) -> list[str]:
    """5 x 4 = 20, 4 x 3 = 12, ... while both numbers are positive."""
    lines = []
    while a > 0 and b > 0:
        lines.append(f"{a} x {b} = {a * b}")
        a, b = a - 1, b - 1
    return lines


def triangle(rows: int, char: str = "*") -> str:
    return "\n".join(" ".join(char * (rows - i)) for i in range(rows))


def pyramid(rows: int) -> str:
    return "\n".join(" " * (rows - i) + "* " * i for i in range(1, rows + 1))


def main() -> None:
    print("5! =", factorial(5))
    print("fibonacci(10):", fibonacci(10))
    print("sum_of_digits(98765):", sum_of_digits(98765))
    print("\n".join(multiplication_steps(5, 4)))
    print(triangle(4))
    print(pyramid(4))


if __name__ == "__main__":
    main()
