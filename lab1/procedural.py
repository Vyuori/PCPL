"""Решение биквадратного уравнения: процедурный подход."""
import sys
from math import isfinite, sqrt


def read_coefficient(name, index):
    value = sys.argv[index] if index < len(sys.argv) else None
    while True:
        if value is None:
            value = input(f"Введите {name}: ")
        try:
            number = float(value)
            if isfinite(number):
                return number
        except ValueError:
            pass
        print(f"Ошибка: {name} должно быть действительным числом.")
        value = None


def roots_from_y(values):
    roots = set()
    for y in values:
        if y > 0:
            roots.update((-sqrt(y), sqrt(y)))
        elif y == 0:
            roots.add(0.0)
    return sorted(roots)


def solve(a, b, c):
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


def main():
    a, b, c = [read_coefficient(n, i)
               for i, n in enumerate("ABC", 1)]
    d, roots = solve(a, b, c)
    if d is None:
        print("Дискриминант не вычисляется (A = 0).")
    else:
        print(f"Дискриминант D = {d:g}")
    if roots is None:
        print("Решение: любое действительное число.")
    elif roots:
        print("Действительные корни:", *[f"{x:.12g}" for x in roots])
    else:
        print("Действительных корней нет.")


if __name__ == "__main__":
    main()
