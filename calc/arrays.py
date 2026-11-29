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
