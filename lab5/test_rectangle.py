import unittest
from rectangle import Rectangle


class TestRectangle(unittest.TestCase):
    def test_square(self):
        rect = Rectangle(4, 4)
        self.assertEqual(rect.square(), 16)

    def test_rectangle(self):
        rect = Rectangle(3, 5)
        self.assertEqual(rect.square(), 15)

    def test_zero(self):
        rect = Rectangle(0, 2)
        self.assertEqual(rect.square(), 0)


if __name__ == '__main__':
    unittest.main()
