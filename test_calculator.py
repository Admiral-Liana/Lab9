import pytest
from calculator import Calculator


@pytest.fixture
def calculator():
    return Calculator()


# Тестирование сложения
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (10, 5, 15),
        (-4, 6, 2),
        (-5, -3, -8),
        (0, 8, 8),
        (2.5, 1.5, 4.0),
    ]
)
def test_add(calculator, a, b, expected):
    assert calculator.add(a, b) == expected


# Тестирование деления
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5),
        (20, 4, 5),
        (15, 3, 5),
        (-10, 2, -5),
        (9, 2, 4.5),
        (0, 5, 0),
    ]
)
def test_divide(calculator, a, b, expected):
    assert calculator.divide(a, b) == expected


# Проверка деления на ноль
def test_divide_by_zero(calculator):
    with pytest.raises(
        ZeroDivisionError,
        match="Деление на ноль невозможно"
    ):
        calculator.divide(10, 0)


# Проверка простых и составных чисел
@pytest.mark.parametrize(
    "number, expected",
    [
        (2, True),
        (3, True),
        (5, True),
        (7, True),
        (11, True),
        (13, True),
        (4, False),
        (6, False),
        (9, False),
        (15, False),
        (1, False),
        (0, False),
        (-5, False),
    ]
)
def test_is_prime_number(calculator, number, expected):
    assert calculator.is_prime_number(number) == expected
