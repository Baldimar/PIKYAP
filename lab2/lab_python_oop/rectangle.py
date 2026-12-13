from lab_python_oop.figure import Figure
from lab_python_oop.color import FigureColor


class Rectangle(Figure):
    FIGURE_TYPE = "Прямоугольник"

    @classmethod
    def get_figure_type(cls):
        return cls.FIGURE_TYPE

    def __init__(self, color_param, width, height):
        self.width = width
        self.height = height
        self.fc = FigureColor()
        self.fc.colorproperty = color_param

    def square(self):
        return self.width * self.height

    def __repr__(self):
        return "{} {} цвета, ширина {}, высота {}, площадь {}.".format(
            self.get_figure_type(), self.fc.colorproperty,
            self.width, self.height, self.square())
