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


def insertion(values, descending=False):
    """Вставлять очередное число в уже упорядоченную часть списка."""
    for index in range(1, len(values)):
        current = values[index]
        position = index
        while position > 0 and out_of_order(values[position - 1], current, descending):
            values[position] = values[position - 1]
            position -= 1
        values[position] = current


def counting(values, descending=False):
    """Перезаписать список, используя число повторений каждого значения."""
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1

    indices = range(len(counts))
    if descending:
        indices = range(len(counts) - 1, -1, -1)
    position = 0
    for index in indices:
        for _ in range(counts[index]):
            values[position] = index + MIN_VALUE
            position += 1


def quick(values, descending=False):
    """Быстрая сортировка с опорным значением из середины."""
    def partition_sort(left, right):
        while left < right:
            pivot = values[(left + right) // 2]
            i, j = left, right
            while i <= j:
                while out_of_order(pivot, values[i], descending):
                    i += 1
                while out_of_order(values[j], pivot, descending):
                    j -= 1
                if i <= j:
                    values[i], values[j] = values[j], values[i]
                    i += 1
                    j -= 1

            # Меньшую часть сортируем рекурсивно, большую обрабатываем циклом.
            if j - left < right - i:
                partition_sort(left, j)
                left = i
            else:
                partition_sort(i, right)
                right = j

    partition_sort(0, len(values) - 1)


def merge(values, descending=False):
    """Сортировка слиянием с сохранением порядка равных элементов."""
    def merge_sort(left, right):
        if left >= right:
            return

        middle = (left + right) // 2
        merge_sort(left, middle)
        merge_sort(middle + 1, right)

        merged = []
        i, j = left, middle + 1
        while i <= middle and j <= right:
            if out_of_order(values[i], values[j], descending):
                merged.append(values[j])
                j += 1
            else:
                merged.append(values[i])
                i += 1

        merged.extend(values[i:middle + 1])
        merged.extend(values[j:right + 1])
        values[left:right + 1] = merged

    merge_sort(0, len(values) - 1)


def heap(values, descending=False):
    """Пирамидальная сортировка с размещением корня в конце кучи."""
    def sift_down(index, size):
        while True:
            chosen = index
            for child in (2 * index + 1, 2 * index + 2):
                if child < size and out_of_order(values[child], values[chosen], descending):
                    chosen = child
            if chosen == index:
                return
            values[index], values[chosen] = values[chosen], values[index]
            index = chosen

    size = len(values)
    for index in range(size // 2 - 1, -1, -1):
        sift_down(index, size)

    for end in range(size - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        sift_down(0, end)


METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
    "quick": quick,
    "merge": merge,
    "heap": heap,
}
