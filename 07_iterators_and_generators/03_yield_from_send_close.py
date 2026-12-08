"""yield from delegation, send() for two-way communication, return values, close()."""


def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


def averager():
    """A coroutine-style generator: send numbers in, get the running mean back."""
    total = count = 0
    average = None
    while True:
        value = yield average
        if value is None:
            return average
        total += value
        count += 1
        average = total / count


def resource():
    print("  open")
    try:
        while True:
            yield "data"
    finally:
        print("  cleanup")


def main() -> None:
    print(list(flatten([1, [2, [3, 4]], 5, [[6]]])))

    avg = averager()
    next(avg)  # prime the generator up to the first yield
    print(avg.send(10), avg.send(20), avg.send(60))
    try:
        avg.send(None)
    except StopIteration as stop:
        print("final average:", stop.value)

    gen = resource()
    print(next(gen))
    gen.close()  # raises GeneratorExit inside, so the finally block runs


if __name__ == "__main__":
    main()
