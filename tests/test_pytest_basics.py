import pytest


def add(a: int, b: int) -> int:
    return a + b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# 1. Basic test & assertion
def test_add_two_numbers():
    result = add(2, 3)
    assert result == 5


# 2. Intentional failure (to inspect pytest's AssertionError diff)
def test_intentional_failure():
    result = add(2, 3)
    assert result == 10


# 3. More assertions (comparisons, membership, floats, exceptions)
def test_more_assertions():
    total = add(10, 15)
    assert total > 20
    assert total != 100

    allowed_statuses = ["pending", "shipped", "delivered"]
    assert "shipped" in allowed_statuses
    assert "cancelled" not in allowed_statuses

    assert divide(1, 3) == pytest.approx(0.333333, rel=1e-4)

    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(5, 0)


# 4. Parameterized testing (@pytest.mark.parametrize)
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (0, 0, 0),
        (-4, 9, 5),
        (10, -3, 7),
    ],
)
def test_add_parameterized(a: int, b: int, expected: int):
    assert add(a, b) == expected