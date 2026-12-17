"""Точка входа mathtool: ввод, вызов расчётов и вывод результатов."""

import sys
from time import perf_counter

from calc import arrays, equation, integration, selection, series, sorting, stats
from cli import build_parser


def handle_solve(args):
    """Получить коэффициенты и вывести решение уравнения."""
    a = args.a
    b = args.b
    c = args.c

    # Коэффициенты задаются либо все в команде, либо все с клавиатуры.
    if a is None and b is None and c is None:
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except ValueError:
            raise ValueError("коэффициент не является целым числом") from None
    elif a is None or b is None or c is None:
        raise ValueError("укажите все три коэффициента либо ни одного")

    kind, discriminant, roots = equation.solve(a, b, c)
    print(f"Уравнение {kind}")
    if discriminant is not None:
        print(f"D = {discriminant}")
    if not roots:
        print("Действительных корней нет")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    return 0


def read_numbers(source):
    """Прочитать не более MAX_COUNT чисел из строк потока."""
    values = []
    for line in source:
        for word in line.split():
            try:
                value = float(word)
            except ValueError:
                raise ValueError(f"{word} не является числом") from None
            values.append(value)
            if len(values) > stats.MAX_COUNT:
                raise ValueError("количество чисел превышает 20")
    stats.validate(values)
    return values


def handle_stats(args):
    """Прочитать файл или stdin и напечатать таблицу показателей."""
    if args.input is None:
        values = read_numbers(sys.stdin)
    else:
        try:
            with open(args.input, encoding="utf-8-sig") as source:
                values = read_numbers(source)
        except OSError:
            raise OSError("файл не открывается") from None
    for label, function, form in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            # form взят из таблицы: "d" для целого, ".3f" для дробного.
            print(f"{label}: {value:{form}}")
    return 0


def handle_series(args):
    """Посчитать ряд и вывести формулу только после успешного расчёта."""
    term, formula = series.FORMULAS[args.func]
    if args.terms is not None:
        result = series.sum_by_terms(term, args.terms)
        count = args.terms
    else:
        result, count = series.sum_by_eps(term, args.eps)
    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {result:.{series.DIGITS}f}")
    return 0


def handle_integrate(args):
    """Проверить пределы и вывести приближённый интеграл."""
    function, formula, low, high, inclusive = integration.FORMULAS[args.func]
    integration.validate(args.start, args.end, args.steps, low, high, inclusive)
    result = integration.integrate(function, args.start, args.end, args.steps)
    print(formula)
    print(f"Значение интеграла: {result:.{integration.DIGITS}f}")
    return 0


def read_array(path):
    """Прочитать целые числа из файла или с клавиатуры."""
    if path is not None:
        with open(path, encoding="utf-8-sig") as source:
            text = source.read()
    else:
        if sys.stdin.isatty():
            print("Введите целые числа. Для окончания нажмите Enter на пустой строке.", file=sys.stderr)
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if not line.strip():
                break
            lines.append(line)
        text = " ".join(lines)

    values = []
    for word in text.replace(",", " ").split():
        try:
            values.append(int(word))
        except ValueError:
            raise ValueError(f"{word} не является целым числом") from None
        if len(values) > arrays.MAX_COUNT:
            raise ValueError(f"количество элементов вне диапазона 1..{arrays.MAX_COUNT}")
    arrays.validate_array(values)
    return values


def write_array(values, path):
    """Напечатать массив или сохранить его одной строкой в UTF-8."""
    text = " ".join(str(value) for value in values)
    if path is None:
        print(text)
    else:
        with open(path, "w", encoding="utf-8") as output:
            output.write(text + "\n")
        print(f"Записано элементов: {len(values)} в файл {path}")


def handle_fill(args):
    """Обработать команду генерации массива."""
    values = arrays.generate(args.count, args.min, args.max, args.seed)
    write_array(values, args.output)
    return 0


def handle_sort(args):
    """Обработать команду сортировки массива."""
    values = read_array(args.input)
    method = sorting.METHODS[args.method]
    descending = args.order == "desc"
    measure(f"sort ({args.method})", method, values, descending)
    write_array(values, args.output)
    print("Массив отсортирован.")
    return 0


def measure(name, operation, *parameters):
    """Выполнить операцию и вывести время без учёта чтения и записи."""
    start = perf_counter()
    result = operation(*parameters)
    elapsed = perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result


def handle_search(args):
    """Обработать команду поиска в массиве."""
    arrays.validate_search_value(args.value)
    values = read_array(args.input)
    arrays.validate_ascending(values)
    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.", file=sys.stderr)
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return 0


def handle_select(args):
    """Найти порядковую статистику в исходном массиве."""
    values = read_array(args.input)
    result = selection.statistic(values, args.rank, args.seed)
    print(f"Значение порядковой статистики: {result}")
    return 0


def handle_shuffle(args):
    """Перемешать массив и вывести его или сохранить в файл."""
    values = read_array(args.input)
    arrays.shuffle(values, args.seed)
    write_array(values, args.output)
    print("Массив перемешан.")
    return 0


HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
    "select": handle_select,
    "shuffle": handle_shuffle,
}


def main(argv):
    """Разобрать параметры и вернуть код 0, 1 либо код ошибки argparse 2."""
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    try:
        # Сначала выбираем функцию по имени команды, затем вызываем её.
        handler = HANDLERS[args.command]
        return handler(args)
    except (ValueError, OSError, EOFError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
