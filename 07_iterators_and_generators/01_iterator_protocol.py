"""Iterables have __iter__; iterators also have __next__ and raise StopIteration."""


class Countdown:
    """An iterable that can be looped over more than once."""

    def __init__(self, start: int):
        self.start = start

    def __iter__(self):
        return CountdownIterator(self.start)


class CountdownIterator:
    def __init__(self, current: int):
        self.current = current

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


def manual_for_loop(iterable):
    """What a for loop does behind the scenes."""
    iterator = iter(iterable)
    items = []
    while True:
        try:
            items.append(next(iterator))
        except StopIteration:
            break
    return items


def main() -> None:
    nums = [4, 3, 2, 1]
    it = iter(nums)
    print(next(it), next(it), list(it), list(it))
    print(hasattr(nums, "__next__"), hasattr(it, "__next__"))

    cd = Countdown(3)
    print(list(cd), list(cd))
    print(manual_for_loop("abc"))

    # iter(callable, sentinel) calls until the sentinel value is returned
    values = iter([1, 2, 0, 5])
    print(list(iter(lambda: next(values), 0)))


if __name__ == "__main__":
    main()
