"""Generator functions use yield to produce values one at a time."""


def squares(numbers):
    for n in numbers:
        yield n * n


def fibonacci(limit):
    a, b = 0, 1
    while a < limit:
        yield a
        a, b = b, a + b


def countdown(n):
    print("  starting")
    while n > 0:
        yield n
        n -= 1
    print("  done")


def read_in_chunks(data: str, size: int):
    for i in range(0, len(data), size):
        yield data[i : i + size]


def main() -> None:
    gen = squares([1, 2, 3, 4])
    print(gen)
    print(next(gen), next(gen), list(gen))

    print(list(fibonacci(100)))

    # Execution pauses at each yield and resumes on the next call
    for value in countdown(3):
        print("  got", value)

    print(list(read_in_chunks("abcdefghij", 4)))

    # Infinite generators are fine as long as the consumer stops
    def naturals():
        n = 1
        while True:
            yield n
            n += 1

    for n in naturals():
        if n > 5:
            break
        print(n, end=" ")
    print()


if __name__ == "__main__":
    main()
