"""Writing a context manager class with __enter__ and __exit__."""

import time


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self  # bound to the name after `as`

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        return False  # do not suppress exceptions


class Transaction:
    """Commit on success, roll back on error."""

    def __init__(self, store: dict):
        self.store = store

    def __enter__(self):
        self.snapshot = dict(self.store)
        return self.store

    def __exit__(self, exc_type, exc, tb):
        if exc_type is not None:
            self.store.clear()
            self.store.update(self.snapshot)
            print(f"  rolled back after {exc_type.__name__}: {exc}")
            return True  # suppress the exception
        print("  committed")
        return False


def main() -> None:
    with Timer() as t:
        sum(range(1_000_000))
    print(f"took {t.elapsed * 1000:.1f} ms")

    accounts = {"tony": 100, "steve": 50}
    with Transaction(accounts) as db:
        db["tony"] -= 30
        db["steve"] += 30
    print(accounts)

    with Transaction(accounts) as db:
        db["tony"] -= 500
        if db["tony"] < 0:
            raise ValueError("negative balance")
    print(accounts)


if __name__ == "__main__":
    main()
