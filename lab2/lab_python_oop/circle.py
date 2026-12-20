from math import pi
from .figure import GeometricFigure
from .color import FigureColor


class Circle(GeometricFigure):
    name = "Круг"

    def __init__(self, radius, color):
        self.radius = self.positive(radius)
        self.color = FigureColor(color)

    def area(self):
        return pi * self.radius ** 2

    def __repr__(self):
        return "{}: радиус {:g}, цвет {}, площадь {:.2f}".format(
            self.get_name(), self.radius, self.color.color, self.area())
