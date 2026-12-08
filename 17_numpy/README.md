# 17 NumPy

Fast arrays and vectorised maths, the base of the scientific Python stack.

## Key points

- `ndarray` holds elements of one type in contiguous memory, so operations run in C instead of Python loops.
- `shape`, `dtype`, `ndim` and `size` describe an array; `reshape` changes the shape without copying when it can.
- `axis=0` works down columns, `axis=1` across rows.
- Boolean masks (`a[a > 0]`) and index arrays select elements without loops.
- Broadcasting compares shapes from the right: each dimension must match or be 1.
- Slicing and `ravel()` usually return views that share memory; `flatten()` and `copy()` return copies.
- Use `np.random.default_rng(seed)` for reproducible random numbers.

Install with `pip install numpy` (included in `requirements.txt`).

## Programs

| File | Covers |
| --- | --- |
| [numpy_basics.ipynb](numpy_basics.ipynb) | Original notebook: creating arrays, reshape, determinant and inverse, axes, broadcasting |
| [01_numpy_essentials.py](01_numpy_essentials.py) | Arrays, aggregation by axis, masks, broadcasting, views, linear algebra, random numbers |
