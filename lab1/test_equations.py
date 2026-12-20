"""Проверки трёх консольных программ без сторонних библиотек."""
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPTS = ("procedural.py", "object_oriented.py", "functional.py")
LAB = Path(__file__).resolve().parent

CASES = (
    (("1", "-5", "4"), "D = 9", "Действительные корни: -2 -1 1 2"),
    (("1", "-2", "1"), "D = 0", "Действительные корни: -1 1"),
    (("1", "0", "1"), "D = -4", "Действительных корней нет."),
    (("1", "0", "-1"), "D = 4", "Действительные корни: -1 1"),
    (("1", "5", "4"), "D = 9", "Действительных корней нет."),
    (("1", "-1", "0"), "D = 1", "Действительные корни: -1 0 1"),
    (("1", "0", "0"), "D = 0", "Действительные корни: 0"),
    (("1", "2", "1"), "D = 0", "Действительных корней нет."),
    (("0", "2", "-8"), "A = 0", "Действительные корни: -2 2"),
    (("0", "1", "3"), "A = 0", "Действительных корней нет."),
    (("0", "0", "0"), "A = 0", "Решение: любое действительное число."),
    (("0", "0", "1"), "A = 0", "Действительных корней нет."),
)


class EquationTests(unittest.TestCase):
    def run_program(self, script, args=(), input_text=""):
        return subprocess.run(
            [sys.executable, str(LAB / script), *args],
            input=input_text,
            text=True,
            encoding="utf-8",
            capture_output=True,
            check=True,
            timeout=10,
        ).stdout

    def test_equations_from_command_line(self):
        for script in SCRIPTS:
            for args, discriminant, roots in CASES:
                with self.subTest(script=script, args=args):
                    output = self.run_program(script, args)
                    self.assertIn(discriminant, output)
                    self.assertIn(roots, output)

    def test_invalid_and_missing_arguments(self):
        for script in SCRIPTS:
            with self.subTest(script=script):
                output = self.run_program(
                    script, ("bad", "-5"), "bad\nnan\n1\nwrong\ninf\n4\n"
                )
                self.assertEqual(output.count("Ошибка: A"), 3)
                self.assertEqual(output.count("Ошибка: C"), 2)
                self.assertIn("Действительные корни: -2 -1 1 2", output)

    def test_keyboard_input(self):
        for script in SCRIPTS:
            with self.subTest(script=script):
                output = self.run_program(script, input_text="1\n-2\n1\n")
                self.assertIn("D = 0", output)
                self.assertIn("Действительные корни: -1 1", output)


if __name__ == "__main__":
    unittest.main()
