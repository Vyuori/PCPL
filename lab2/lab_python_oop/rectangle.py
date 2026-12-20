from .figure import GeometricFigure
from .color import FigureColor


class Rectangle(GeometricFigure):
    name = "Прямоугольник"

    def __init__(self, width, height, color):
        self.width = self.positive(width)
        self.height = self.positive(height)
        self.color = FigureColor(color)

    def area(self):
        return self.width * self.height

    def __repr__(self):
        return "{}: ширина {:g}, высота {:g}, цвет {}, площадь {:.2f}".format(
            self.get_name(), self.width, self.height,
            self.color.color, self.area())
