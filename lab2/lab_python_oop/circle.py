import math
from lab_python_oop.figure import Figure
from lab_python_oop.color import FigureColor


class Circle(Figure):
    FIGURE_TYPE = "Круг"

    @classmethod
    def get_figure_type(cls):
        return cls.FIGURE_TYPE

    def __init__(self, color_param, radius):
        self.radius = radius
        self.fc = FigureColor()
        self.fc.colorproperty = color_param

    def square(self):
        return math.pi * self.radius ** 2

    def __repr__(self):
        return "{} {} цвета, радиус {}, площадь {:.2f}.".format(
            self.get_figure_type(), self.fc.colorproperty,
            self.radius, self.square())
