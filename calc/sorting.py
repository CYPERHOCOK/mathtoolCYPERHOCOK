"""Сортировки массивов с изменением переданного списка."""

from calc.arrays import MIN_VALUE, MAX_VALUE

def out_of_order(first, second, descending):
    """Проверить, нарушает ли пара выбранное направление."""
    if descending:
        return first < second
    return first > second


def bubble(values, descending=False):
    """Сортировать соседними обменами до прохода без обменов."""
    for pass_index in range(len(values) - 1):
        swapped = False
        for index in range(len(values) - 1 - pass_index):
            if out_of_order(values[index], values[index + 1], descending):
                values[index], values[index + 1] = values[index + 1], values[index]
                swapped = True
        if not swapped:
            break


def selection(values, descending=False):
    """На каждой позиции ставить нужный крайний элемент остатка."""
    for index in range(len(values) - 1):
        best = index
        for candidate in range(index + 1, len(values)):
            if out_of_order(values[best], values[candidate], descending):
                best = candidate
        values[index], values[best] = values[best], values[index]


METHODS = {"bubble": bubble, "selection": selection}
