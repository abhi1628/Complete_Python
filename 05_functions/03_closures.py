"""Closures: inner functions that remember variables from the enclosing scope."""


def multiplier(factor):
    def multiply(n):
        return n * factor

    return multiply


def running_average():
    values = []

    def add(value):
        values.append(value)
        return sum(values) / len(values)

    return add


def late_binding_pitfall():
    funcs = [lambda: i for i in range(3)]  # noqa: B023
    fixed = [lambda i=i: i for i in range(3)]
    return [f() for f in funcs], [f() for f in fixed]


def main() -> None:
    double, triple = multiplier(2), multiplier(3)
    print(double(5), triple(5))
    print("cell contents:", double.__closure__[0].cell_contents)

    avg = running_average()
    print(avg(10), avg(20), avg(60))

    late, fixed = late_binding_pitfall()
    print("late binding:", late, "| default argument fix:", fixed)


if __name__ == "__main__":
    main()
