class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def square(self):
        return self.width * self.height


class AreaAdapter:
    def __init__(self, rectangle):
        self.rectangle = rectangle

    def area(self):
        return self.rectangle.square()
