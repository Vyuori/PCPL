from abc import ABC, abstractmethod
from math import isfinite


class GeometricFigure(ABC):
    name = "Геометрическая фигура"

    @abstractmethod
    def area(self):
        """Вычислить площадь."""

    @classmethod
    def get_name(cls):
        return cls.name

    @staticmethod
    def positive(value):
        value = float(value)
        if not isfinite(value) or value <= 0:
            raise ValueError("Размер должен быть положительным")
        return value
