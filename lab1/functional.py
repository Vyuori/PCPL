"""Биквадратное уравнение: функциональный подход (Python 3.10+)."""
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


def roots_from_y(y):
    match y:
        case 0:
            return (0.0,)
        case _ if y > 0:
            return (-sqrt(y), sqrt(y))
        case _:
            return ()


def combine(values):
    return tuple(sorted({x for y in values for x in roots_from_y(y)}))


def solve(a, b, c):
    match (a, b, c):
        case (0, 0, 0):
            return None, None
        case (0, 0, _):
            return None, ()
        case (0, _, _):
            return None, roots_from_y(-c / b)
        case _:
            d = b ** 2 - 4 * a * c
            match d:
                case _ if d < 0:
                    return d, ()
                case 0:
                    return d, combine((-b / (2 * a),))
                case _:
                    y1 = (-b - sqrt(d)) / (2 * a)
                    y2 = (-b + sqrt(d)) / (2 * a)
                    return d, combine((y1, y2))


def main():
    args = tuple(read_coefficient(n, i)
                 for i, n in enumerate("ABC", 1))
    d, roots = solve(*args)
    match d:
        case None:
            print("Дискриминант не вычисляется (A = 0).")
        case _:
            print(f"Дискриминант D = {d:g}")
    match roots:
        case None:
            print("Решение: любое действительное число.")
        case ():
            print("Действительных корней нет.")
        case _:
            print("Действительные корни:",
                  *[f"{x:.12g}" for x in roots])


if __name__ == "__main__":
    main()
