"""Модифицированный фрагмент процедурной программы ЛР №1."""
from math import isfinite, sqrt


def roots_from_y(values):
    roots = set()
    for y in values:
        if y > 0:
            roots.update((-sqrt(y), sqrt(y)))
        elif y == 0:
            roots.add(0.0)
    return sorted(roots)


def solve(a, b, c):
    a, b, c = map(float, (a, b, c))
    if not all(map(isfinite, (a, b, c))):
        raise ValueError("Коэффициенты должны быть конечными")
    if a == 0:
        if b == 0:
            return None, None if c == 0 else []
        return None, roots_from_y([-c / b])
    d = b ** 2 - 4 * a * c
    if d < 0:
        return d, []
    if d == 0:
        return d, roots_from_y([-b / (2 * a)])
    y1 = (-b - sqrt(d)) / (2 * a)
    y2 = (-b + sqrt(d)) / (2 * a)
    return d, roots_from_y([y1, y2])


def read_number(name, reader=input, writer=print):
    while True:
        try:
            number = float(reader(f"Введите {name}: "))
            if isfinite(number):
                return number
        except ValueError:
            pass
        writer("Некорректный коэффициент")


def main(reader=input, writer=print):
    coefficients = [read_number(n, reader, writer) for n in "ABC"]
    d, roots = solve(*coefficients)
    writer(f"D = {d}, корни: {roots}")


if __name__ == "__main__":
    main()
