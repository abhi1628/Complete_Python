"""Name lookup follows LEGB: Local, Enclosing, Global, Built-in."""

counter = 0
x = "global x"


def read_global():
    return x  # no assignment here, so x is looked up in the global scope


def shadow_global():
    x = "local x"  # creates a new local name
    return x


def increment():
    global counter
    counter += 1


def outer():
    x = "enclosing x"

    def inner():
        return x

    return inner()


def make_counter():
    count = 0

    def step():
        nonlocal count  # rebind the enclosing variable
        count += 1
        return count

    return step


def broken_increment():
    # The assignment below makes counter local to the whole function,
    # so the read on the first line fails.
    counter += 1  # noqa: F823
    return counter


def main() -> None:
    print(read_global(), "|", shadow_global(), "|", x)
    increment()
    increment()
    print("counter:", counter)
    print(outer())
    step = make_counter()
    print(step(), step(), step())
    print("len is a built-in:", len("abc"))
    try:
        broken_increment()
    except UnboundLocalError as exc:
        print("UnboundLocalError:", exc)


if __name__ == "__main__":
    main()
