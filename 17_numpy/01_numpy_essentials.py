"""NumPy essentials: arrays, vectorised maths, broadcasting, axes, linear algebra."""

import numpy as np


def main() -> None:
    a = np.arange(1, 10).reshape(3, 3)
    print(a, a.shape, a.dtype, a.size, a.ndim, sep="\n")

    print("row sums (axis=1):", a.sum(axis=1), "| column sums (axis=0):", a.sum(axis=0))
    print("mean:", a.mean(), "| std:", round(a.std(), 3), "| max per column:", a.max(axis=0))

    # Vectorised operations replace Python loops
    x = np.linspace(0, 1, 5)
    print(x, x**2, np.sqrt(x).round(2))

    # Boolean masks and fancy indexing
    print(a[a % 2 == 0], a[[0, 2]], a[:, 1], a[1:, :2])

    # Broadcasting: shapes are compared from the right; sizes must match or be 1
    col = np.array([[10], [20], [30]])  # shape (3, 1)
    row = np.array([1, 2, 3])  # shape (3,)
    print(col + row)

    # Views vs copies
    flat_copy = a.flatten()
    flat_view = a.ravel()
    flat_view[0] = 100
    print("ravel shares memory:", a[0, 0] == 100, "| flatten copy unchanged:", flat_copy[0] == 1)

    # Linear algebra
    m = np.array([[67, 19], [39, 13]])
    print("det:", round(np.linalg.det(m), 2))
    print("inverse @ m is identity:", np.allclose(np.linalg.inv(m) @ m, np.eye(2)))
    coeffs = np.linalg.solve(np.array([[3, 1], [1, 2]]), np.array([9, 8]))  # 3x+y=9, x+2y=8
    print("solution x, y:", coeffs)

    # Reproducible random numbers
    rng = np.random.default_rng(seed=42)
    sample = rng.normal(loc=50, scale=10, size=1000)
    print(f"sample mean {sample.mean():.2f}, std {sample.std():.2f}")


if __name__ == "__main__":
    main()
