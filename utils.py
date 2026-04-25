"""Модуль с полезными функциями для работы со строками и списками."""


def reverse_string(text: str) -> str:
    """Разворачивает строку в обратном порядке."""
    return text[::-1]


def is_palindrome(text: str) -> bool:
    """Проверяет, является ли строка палиндромом."""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def count_vowels(text: str) -> int:
    """Подсчитывает количество гласных букв в строке."""
    vowels = "aeiouаеёиоуыэюя"
    return sum(1 for char in text.lower() if char in vowels)


def find_max(numbers: list) -> float:
    """Находит максимальное число в списке."""
    if not numbers:
        raise ValueError("Список не может быть пустым")
    return max(numbers)


def find_min(numbers: list) -> float:
    """Находит минимальное число в списке."""
    if not numbers:
        raise ValueError("Список не может быть пустым")
    return min(numbers)


def calculate_average(numbers: list) -> float:
    """Вычисляет среднее арифметическое списка чисел."""
    if not numbers:
        raise ValueError("Список не может быть пустым")
    return sum(numbers) / len(numbers)


def filter_positive(numbers: list) -> list:
    """Фильтрует только положительные числа из списка."""
    return [num for num in numbers if num > 0]


if __name__ == "__main__":
    print(f"reverse_string('hello') = {reverse_string('hello')}")
    print(f"is_palindrome('А роза упала на лапу Азора') = {is_palindrome('А роза упала на лапу Азора')}")
    print(f"count_vowels('Привет мир') = {count_vowels('Привет мир')}")
    print(f"find_max([1, 5, 3, 9, 2]) = {find_max([1, 5, 3, 9, 2])}")
    print(f"calculate_average([1, 2, 3, 4, 5]) = {calculate_average([1, 2, 3, 4, 5])}")
    print(f"filter_positive([-1, 2, -3, 4, 0, 5]) = {filter_positive([-1, 2, -3, 4, 0, 5])}")
