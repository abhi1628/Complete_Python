"""Properties give attribute syntax with validation. Underscores are conventions."""


class Temperature:
    def __init__(self, celsius: float):
        self.celsius = celsius  # goes through the setter

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:  # read-only computed attribute
        return self._celsius * 9 / 5 + 32


class Account:
    def __init__(self, owner: str, pin: str):
        self.owner = owner  # public
        self._balance = 0  # "internal": a convention, not enforced
        self.__pin = pin  # name-mangled to _Account__pin

    def check_pin(self, pin: str) -> bool:
        return pin == self.__pin


def main() -> None:
    t = Temperature(25)
    print(t.celsius, t.fahrenheit)
    t.celsius = 100
    print(t.fahrenheit)
    try:
        t.celsius = -300
    except ValueError as exc:
        print("ValueError:", exc)
    try:
        t.fahrenheit = 0  # type: ignore[misc]
    except AttributeError as exc:
        print("AttributeError:", exc)

    acc = Account("Tony", "1234")
    print(acc._balance, acc.check_pin("1234"))
    try:
        acc.__pin  # noqa: B018
    except AttributeError:
        print("__pin is not visible by that name")
    print("mangled name still works:", acc._Account__pin)


if __name__ == "__main__":
    main()
