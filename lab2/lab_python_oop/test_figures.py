import unittest
from math import pi
from .figure import GeometricFigure
from .color import FigureColor
from . import Rectangle, Circle, Square


class FigureTests(unittest.TestCase):
    def test_rectangle(self):
        figure = Rectangle(5, 5, "синий")
        self.assertEqual(figure.area(), 25)
        self.assertEqual(figure.color.color, "синий")

    def test_circle(self):
        self.assertAlmostEqual(Circle(5, "зелёный").area(), 25 * pi)

    def test_square(self):
        figure = Square(5, "красный")
        self.assertIsInstance(figure, Rectangle)
        self.assertEqual(figure.area(), 25)
        self.assertEqual(figure.get_name(), "Квадрат")

    def test_abstract(self):
        with self.assertRaises(TypeError):
            GeometricFigure()

    def test_validation(self):
        with self.assertRaises(ValueError):
            Circle(0, "зелёный")
        with self.assertRaises(ValueError):
            FigureColor("")


if __name__ == "__main__":
    unittest.main()
