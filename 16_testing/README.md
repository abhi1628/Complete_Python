# 16 Testing

Checking code automatically with pytest, unittest and doctest.

## Key points

- pytest discovers files named `test_*.py` and functions named `test_*`, and uses plain `assert` with detailed failure output.
- Fixtures (`@pytest.fixture`) build test data and resources; built-ins include `tmp_path` (a temporary folder), `capsys` (captured output) and `monkeypatch` (temporary changes to env vars and attributes).
- `@pytest.mark.parametrize` runs one test over many inputs.
- `pytest.raises(Error, match=...)` asserts that code raises.
- `unittest.mock.Mock` stands in for slow or external dependencies. Code that receives its dependencies as arguments (dependency injection) is easiest to test.
- `unittest` is the standard-library framework with class-based tests; pytest runs those too.
- Doctests in docstrings double as examples and tests.
- Test behaviour, not implementation: one reason to fail per test, clear names, no dependence on test order.

Run from the repository root:

```
pytest 16_testing -v
python -m unittest discover -s 16_testing -p "test_*unittest.py"
```

## Programs

| File | Covers |
| --- | --- |
| [shopping_cart.py](shopping_cart.py) | The code under test, with doctests |
| [test_shopping_cart_pytest.py](test_shopping_cart_pytest.py) | Fixtures, parametrize, exceptions, `tmp_path`, `Mock`, `monkeypatch` |
| [test_shopping_cart_unittest.py](test_shopping_cart_unittest.py) | The same ideas with `unittest.TestCase` |
| [01_assert_and_doctest.py](01_assert_and_doctest.py) | `assert` and running doctests |

Every other topic is tested too: [tests/test_scripts.py](../tests/test_scripts.py) runs each example script, and the projects ship their own test files.
