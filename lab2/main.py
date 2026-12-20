from colorama import Fore, Style, just_fix_windows_console
from lab_python_oop import Rectangle, Circle, Square


def main():
    just_fix_windows_console()
    n = 5
    print("Номер варианта: {}".format(n))
    figures = [
        (Rectangle(n, n, "синий"), Fore.BLUE),
        (Circle(n, "зелёный"), Fore.GREEN),
        (Square(n, "красный"), Fore.RED),
    ]
    for figure, color in figures:
        print(color + repr(figure) + Style.RESET_ALL)


if __name__ == "__main__":
    main()
