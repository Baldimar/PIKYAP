from lab_python_oop.rectangle import Rectangle


class Square(Rectangle):
    FIGURE_TYPE = "Квадрат"

    def __init__(self, color_param, side):
        super().__init__(color_param, side, side)

    def __repr__(self):
        return "{} {} цвета, сторона {}, площадь {}.".format(
            self.get_figure_type(), self.fc.colorproperty,
            self.width, self.square())
