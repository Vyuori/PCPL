import unittest
from io import StringIO
from contextlib import redirect_stdout
from .field import field
from .gen_random import gen_random
from .unique import Unique
from .print_result import print_result
from .cm_timer import cm_timer_1, cm_timer_2
from .process_data import f1, f2, f3, f4


class FunctionalTests(unittest.TestCase):
    def test_field(self):
        data = [{"a": 0, "b": None}, {"a": None}, {"b": False}]
        self.assertEqual(list(field(data, "a")), [0])
        self.assertEqual(list(field(data, "a", "b")),
                         [{"a": 0}, {"b": False}])

    def test_random(self):
        values = list(gen_random(30, 1, 3))
        self.assertEqual(len(values), 30)
        self.assertTrue(all(1 <= n <= 3 for n in values))

    def test_unique(self):
        self.assertEqual(list(Unique(["A", "a", "B"], ignore_case=True)),
                         ["A", "B"])
        self.assertEqual(list(Unique(i % 2 for i in range(6))), [0, 1])

    def test_decorator(self):
        @print_result
        def value():
            return {"x": 1}
        out = StringIO()
        with redirect_stdout(out):
            self.assertEqual(value(), {"x": 1})
        self.assertEqual(out.getvalue(), "value\nx = 1\n")

    def test_timers(self):
        out = StringIO()
        with redirect_stdout(out):
            with cm_timer_1():
                pass
            with cm_timer_2():
                pass
        self.assertEqual(out.getvalue().count("time:"), 2)

    def test_pipeline(self):
        data = [{"job-name": "Программист C#"},
                {"job-name": "программист C#"},
                {"job-name": "Аналитик"}]
        with redirect_stdout(StringIO()):
            result = f4(f3(f2(f1(data))))
        self.assertEqual(len(result), 1)
        self.assertIn("Программист C# с опытом Python", result[0])
        salary = int(result[0].split("зарплата ")[1].split()[0])
        self.assertTrue(100_000 <= salary <= 200_000)


if __name__ == "__main__":
    unittest.main()
