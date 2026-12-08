"""Nested comprehensions. The for clauses read left to right like nested loops."""


def main() -> None:
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

    flat = [x for row in matrix for x in row]
    print("flatten:", flat)

    transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
    print("transpose:", transposed, "| zip:", [list(col) for col in zip(*matrix)])

    pairs = [(x, y) for x in "ab" for y in range(2)]
    print("cartesian:", pairs)

    table = [[i * j for j in range(1, 4)] for i in range(1, 4)]
    for row in table:
        print(row)

    # Pythagorean triples below 20
    triples = [(a, b, c) for a in range(1, 20) for b in range(a, 20) for c in range(b, 20) if a * a + b * b == c * c]
    print(triples)

    # When a comprehension needs more than two loops or complex logic,
    # a plain loop or a helper function is easier to read.


if __name__ == "__main__":
    main()
