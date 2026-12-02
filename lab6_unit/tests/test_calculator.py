"""ЛР6: модульные тесты класса Calculator (pytest, параметризация, проверка исключений)."""
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))  # чтобы импортировать calculator.py из папки выше
from calculator import Calculator  # noqa: E402


# Фикстура: новый объект Calculator для каждого теста
@pytest.fixture
def calc():
    return Calculator()


# Сложение целых: положительные, отрицательные, ноль, большие числа
@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (-4, -6, -10),
    (-7, 7, 0),
    (0, 0, 0),
    (10**12, 10**12, 2 * 10**12),
])
def test_add_integers(calc, a, b, expected):
    assert calc.add(a, b) == expected


# Сложение дробей: сравнение через approx из-за погрешности float
@pytest.mark.parametrize("a, b, expected", [(0.1, 0.2, 0.3), (2.5, -1.25, 1.25)])
def test_add_floats(calc, a, b, expected):
    assert calc.add(a, b) == pytest.approx(expected)


# Вычитание
@pytest.mark.parametrize("a, b, expected", [(10, 4, 6), (4, 10, -6), (-3, -3, 0), (5.5, 0.5, 5.0)])
def test_subtract(calc, a, b, expected):
    assert calc.subtract(a, b) == pytest.approx(expected)


# Умножение: разные знаки, умножение на 0, дроби
@pytest.mark.parametrize("a, b, expected", [(3, 4, 12), (-3, 4, -12), (-3, -4, 12), (7, 0, 0), (0.5, 0.5, 0.25)])
def test_multiply(calc, a, b, expected):
    assert calc.multiply(a, b) == pytest.approx(expected)


# Деление: целый и дробный результат, отрицательные, ноль в числителе
@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (7, 2, 3.5),
    (-9, 3, -3),
    (0, 5, 0),
    (1, 3, 0.3333333333),
])
def test_divide(calc, a, b, expected):
    assert calc.divide(a, b) == pytest.approx(expected)


# Деление на ноль должно вызывать ZeroDivisionError с нужным текстом
@pytest.mark.parametrize("a", [1, -5, 0, 2.5])
def test_divide_by_zero_raises(calc, a):
    with pytest.raises(ZeroDivisionError, match="Деление на ноль невозможно"):  # тест пройден, только если внутри блока возникло это исключение
        calc.divide(a, 0)


# Деление на 0.0 (дробный ноль) — тоже исключение
def test_divide_by_float_zero_raises(calc):
    with pytest.raises(ZeroDivisionError):
        calc.divide(1, 0.0)


# Простые числа -> True
@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13, 97, 7919])
def test_is_prime_true(calc, n):
    assert calc.is_prime_number(n) is True


# Не простые (включая граничные 0, 1 и отрицательное) -> False
@pytest.mark.parametrize("n", [-7, 0, 1, 4, 9, 15, 25, 100, 7917])
def test_is_prime_false(calc, n):
    assert calc.is_prime_number(n) is False


# Нечисловые аргументы в арифметике -> TypeError
@pytest.mark.parametrize("method, args", [
    ("add", ("2", 3)),
    ("subtract", (None, 1)),
    ("multiply", ([1], 2)),
    ("divide", (True, 2)),
])
def test_non_numeric_arguments_raise_type_error(calc, method, args):
    with pytest.raises(TypeError):
        getattr(calc, method)(*args)  # вызвать метод по имени из параметров


# is_prime_number принимает только int -> иначе TypeError
@pytest.mark.parametrize("n", [2.0, "7", None])
def test_is_prime_requires_int(calc, n):
    with pytest.raises(TypeError):
        calc.is_prime_number(n)
