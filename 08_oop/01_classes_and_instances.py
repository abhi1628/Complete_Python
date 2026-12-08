"""Classes, instances, instance vs class attributes, and methods."""


class BankAccount:
    bank_name = "PyBank"  # class attribute, shared by all instances
    _next_id = 1

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner  # instance attributes
        self.balance = balance
        self.account_id = BankAccount._next_id
        BankAccount._next_id += 1

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self.balance})"


def main() -> None:
    a = BankAccount("Tony", 100)
    b = BankAccount("Steve")
    a.deposit(50)
    a.withdraw(30)
    print(a, b, a.account_id, b.account_id)

    print(vars(a))
    print(type(a).__name__, isinstance(a, BankAccount), type(BankAccount))

    # Attribute lookup: instance first, then class
    print(a.bank_name, BankAccount.bank_name)
    a.bank_name = "Shadow"  # creates an instance attribute, class is untouched
    print(a.bank_name, b.bank_name, BankAccount.bank_name)

    # getattr / setattr / hasattr / delattr
    setattr(b, "nickname", "Cap")
    print(getattr(b, "nickname"), getattr(b, "missing", "default"), hasattr(b, "owner"))
    delattr(b, "nickname")

    # A method call is a function call with the instance as the first argument
    BankAccount.deposit(b, 10)
    print(b.balance, a.deposit, BankAccount.deposit)

    try:
        b.withdraw(1000)
    except ValueError as exc:
        print("ValueError:", exc)


if __name__ == "__main__":
    main()
