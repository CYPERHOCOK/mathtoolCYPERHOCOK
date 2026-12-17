"""Поиск k-го по величине элемента с разбиением Ломуто."""

import random


def partition(values, left, right, rng):
    """Поставить опорный элемент на окончательную позицию и вернуть её."""
    chosen = rng.randint(left, right)
    values[chosen], values[right] = values[right], values[chosen]
    pivot = values[right]
    position = left
    for index in range(left, right):
        if values[index] <= pivot:
            values[position], values[index] = values[index], values[position]
            position += 1
    values[position], values[right] = values[right], values[position]
    return position


def statistic(values, k, seed=None):
    """Найти число на месте k по возрастанию, считая с единицы."""
    if isinstance(k, bool) or not isinstance(k, int) or not 1 <= k <= len(values):
        raise ValueError("номер k должен быть целым числом от 1 до длины массива")

    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1
    while left < right:
        position = partition(values, left, right, rng)
        if position == target:
            return values[position]
        if target < position:
            right = position - 1
        else:
            left = position + 1
    return values[left]
