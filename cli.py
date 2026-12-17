"""Разбор команды и её параметров средствами argparse."""

import argparse

from calc import arrays, sorting

from calc.series import FORMULAS as SERIES_FORMULAS
from calc.integration import FORMULAS as INTEGRATION_FORMULAS


def build_parser():
    """Создать разборщик с отдельными параметрами команд."""
    parser = argparse.ArgumentParser(
        prog="mathtool", description="Уравнения, статистика, ряды, интегралы и обработка массивов.",
        allow_abbrev=False,
    )
    commands = parser.add_subparsers(dest="command")
    solve = commands.add_parser("solve", help="Решение уравнения", allow_abbrev=False)
    for name in ("a", "b", "c"):
        solve.add_argument(f"-{name}", type=int, help=f"Целый коэффициент {name.upper()}, |значение| <= 10000")
    stats = commands.add_parser("stats", help="Показатели последовательности", allow_abbrev=False)
    stats.add_argument("--input", help="Файл UTF-8 с числами, иначе стандартный ввод")
    series = commands.add_parser("series", help="Сумма знакочередующегося ряда", allow_abbrev=False)
    series.add_argument("--func", choices=sorted(SERIES_FORMULAS), required=True, help="Имя ряда")
    stopping = series.add_mutually_exclusive_group(required=True)
    stopping.add_argument("--terms", type=int, help="Количество слагаемых от 1 до 10000")
    stopping.add_argument("--eps", type=float, help="Точность 0 < eps <= 0.0001")
    integration_limits = ["Допустимые пределы для --from и --to:"]
    for name in sorted(INTEGRATION_FORMULAS):
        _, _, low, high, inclusive = INTEGRATION_FORMULAS[name]
        left, right = ("[", "]") if inclusive else ("(", ")")
        integration_limits.append(f"  {name}: {left}{low}; {high}{right}")
    integrate = commands.add_parser(
        "integrate",
        help="Метод левых прямоугольников",
        allow_abbrev=False,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="\n".join(integration_limits),
    )
    integrate.add_argument("--func", choices=sorted(INTEGRATION_FORMULAS), required=True, help="Имя подынтегральной функции")
    integrate.add_argument("--from", dest="start", type=float, required=True, help="Нижний предел")
    integrate.add_argument("--to", dest="end", type=float, required=True, help="Верхний предел")
    integrate.add_argument("--steps", type=int, required=True, help="Количество шагов от 1 до 100000")
    fill = commands.add_parser("fill", help="Генерация массива", allow_abbrev=False)
    fill.add_argument("-c", "--count", type=int, required=True, help="Количество элементов")
    fill.add_argument("--min", type=int, default=arrays.MIN_VALUE, help="Нижняя граница значений")
    fill.add_argument("--max", type=int, default=arrays.MAX_VALUE, help="Верхняя граница значений")
    fill.add_argument("--seed", type=int, help="Начальное значение генератора")
    fill.add_argument("-o", "--output", help="Файл результата")

    sort = commands.add_parser("sort", help="Сортировка массива", allow_abbrev=False)
    sort.add_argument("-m", "--method", choices=sorted(sorting.METHODS), required=True, help="Метод сортировки")
    sort.add_argument("--order", choices=("asc", "desc"), default="asc", help="Направление сортировки")
    sort.add_argument("-i", "--input", help="Файл с массивом")
    sort.add_argument("-o", "--output", help="Файл результата")

    search = commands.add_parser("search", help="Двоичный поиск", allow_abbrev=False)
    search.add_argument("-v", "--value", type=int, required=True, help="Искомое значение")
    search.add_argument("-i", "--input", help="Файл с массивом по возрастанию")

    select = commands.add_parser("select", help="Поиск k-го числа по возрастанию", allow_abbrev=False)
    select.add_argument("-k", "--rank", type=int, required=True, help="Номер от 1 до длины массива")
    select.add_argument("-i", "--input", help="Файл с массивом")
    select.add_argument("--seed", type=int, help="Начальное значение генератора")

    shuffle = commands.add_parser("shuffle", help="Перемешивание массива", allow_abbrev=False)
    shuffle.add_argument("-i", "--input", help="Файл с массивом")
    shuffle.add_argument("-o", "--output", help="Файл результата")
    shuffle.add_argument("--seed", type=int, help="Начальное значение генератора")
    return parser
