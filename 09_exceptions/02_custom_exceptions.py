"""Define an exception hierarchy for your own code."""


class BankError(Exception):
    """Base class for all errors raised by this module."""


class InsufficientFunds(BankError):
    def __init__(self, balance: float, amount: float):
        super().__init__(f"balance {balance} is less than {amount}")
        self.balance = balance
        self.amount = amount

    @property
    def shortfall(self) -> float:
        return self.amount - self.balance


class AccountLocked(BankError):
    pass


def withdraw(balance: float, amount: float, locked: bool = False) -> float:
    if locked:
        raise AccountLocked("account is locked")
    if amount > balance:
        raise InsufficientFunds(balance, amount)
    return balance - amount


def main() -> None:
    print(withdraw(100, 30))
    try:
        withdraw(100, 250)
    except InsufficientFunds as exc:
        print(f"{exc} (short by {exc.shortfall})")

    # Callers can catch the base class to handle every error from this module
    for locked in (True, False):
        try:
            withdraw(10, 20, locked=locked)
        except BankError as exc:
            print(type(exc).__name__, "->", exc)


if __name__ == "__main__":
    main()
