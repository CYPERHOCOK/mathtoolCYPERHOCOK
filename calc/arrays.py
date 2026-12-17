"""Ограничения и операции над массивами целых чисел."""

import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def validate_array(values):
    """Проверить размер массива и диапазон элементов."""
    if not 1 <= len(values) <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    for value in values:
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(f"значение {value} вне диапазона {MIN_VALUE}..{MAX_VALUE}")


def generate(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создать список случайных целых чисел с указанными границами."""
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")
    if not MIN_VALUE <= low <= high <= MAX_VALUE:
        raise ValueError(f"границы должны удовлетворять {MIN_VALUE} <= min <= max <= {MAX_VALUE}")
    generator = random.Random(seed)
    values = []
    for _ in range(count):
        values.append(generator.randint(low, high))
    return values


def validate_search_value(value):
    """Проверить допустимый диапазон искомого числа."""
    if abs(value) > MAX_SEARCH:
        raise ValueError(f"искомое значение вне диапазона -{MAX_SEARCH}..{MAX_SEARCH}")


def validate_ascending(values):
    """Проверить, что числа расположены по неубыванию."""
    for index in range(len(values) - 1):
        if values[index] > values[index + 1]:
            raise ValueError("массив не упорядочен по возрастанию")


def binary_search(values, target):
    """Найти индекс одного вхождения либо вернуть None."""
    left = 0
    right = len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return None


def shuffle(values, seed=None):
    """Перемешать список на месте алгоритмом Фишера–Йетса."""
    rng = random.Random(seed)
    for index in range(len(values) - 1, 0, -1):
        chosen = rng.randint(0, index)
        values[index], values[chosen] = values[chosen], values[index]
