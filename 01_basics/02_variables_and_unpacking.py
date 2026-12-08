"""Names, references, multiple assignment and star unpacking."""


def main() -> None:
    # A variable is a name bound to an object
    a = [1, 2, 3]
    b = a
    b.append(4)
    print("a:", a, "| a is b:", a is b)

    # Swap without a temporary variable
    x, y = 5, 6
    x, y = y, x
    print("swapped:", x, y)

    # Star unpacking collects the rest into a list
    first, *middle, last = [5, 6, 7, 8, 9]
    print("first:", first, "| middle:", middle, "| last:", last)

    head, *_ = "python"
    print("head:", head)

    # Nested unpacking
    (name, age), city = ("Tony", 48), "New York"
    print(name, age, city)

    # Chained assignment binds every name to the same object
    p = q = []
    p.append(1)
    print("p:", p, "| q:", q)

    # Augmented assignment on mutable vs immutable objects
    t = (1, 2)
    t_id = id(t)
    t += (3,)
    print("tuple += makes a new object:", id(t) != t_id)
    lst = [1, 2]
    lst_id = id(lst)
    lst += [3]
    print("list += mutates in place:", id(lst) == lst_id)

    # Walrus operator (3.8+): assign inside an expression
    data = [3, 8, 1, 9, 4]
    if (n := len(data)) > 3:
        print(f"list has {n} items")


if __name__ == "__main__":
    main()
