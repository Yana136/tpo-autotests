"""ЛР6: класс Calculator с бизнес-логикой для модульного тестирования."""
import math  # math.isqrt — целый квадратный корень
from numbers import Real  # Real — любое действительное число (int, float)


# Класс с арифметикой и проверкой числа на простоту
class Calculator:
    @staticmethod
    # Проверка аргументов: только числа; bool не принимаем (True/False — не числа)
    def _check(*args):
        for a in args:
            if isinstance(a, bool) or not isinstance(a, Real):
                raise TypeError(f"Ожидалось число, получено: {a!r}")

    # Сложение
    def add(self, a, b):
        self._check(a, b)
        return a + b

    # Вычитание
    def subtract(self, a, b):
        self._check(a, b)
        return a - b

    # Умножение
    def multiply(self, a, b):
        self._check(a, b)
        return a * b

    # Деление; при делении на 0 — исключение ZeroDivisionError
    def divide(self, a, b):
        self._check(a, b)
        if b == 0:
            raise ZeroDivisionError("Деление на ноль невозможно")
        return a / b

    # Является ли целое число простым
    def is_prime_number(self, n):
        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError(f"Ожидалось целое число, получено: {n!r}")
        if n < 2:  # 0, 1 и отрицательные — не простые
            return False
        if n % 2 == 0:  # из чётных простое только 2
            return n == 2
        for d in range(3, math.isqrt(n) + 1, 2):  # проверяем нечётные делители до корня из n
            if n % d == 0:
                return False
        return True
