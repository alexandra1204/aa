"""Простой калькулятор для демонстрации."""


class Calculator:
    """Класс калькулятора с базовыми операциями."""

    def add(self, a: float, b: float) -> float:
        """Сложение двух чисел."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Вычитание второго числа из первого."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Умножение двух чисел."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Деление первого числа на второе."""
        if b == 0:
            raise ValueError("Деление на ноль невозможно")
        return a / b

    def power(self, base: float, exponent: float) -> float:
        """Возведение в степень."""
        return base ** exponent


if __name__ == "__main__":
    calc = Calculator()
    print(f"2 + 3 = {calc.add(2, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"5 * 6 = {calc.multiply(5, 6)}")
    print(f"20 / 4 = {calc.divide(20, 4)}")
    print(f"2 ^ 3 = {calc.power(2, 3)}")
