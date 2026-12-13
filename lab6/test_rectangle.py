import unittest
from unittest.mock import Mock
from rectangle import Rectangle, AreaAdapter


class TestRectangle(unittest.TestCase):
    def test_square(self):
        rect = Rectangle(4, 4)
        self.assertEqual(AreaAdapter(rect).area(), 16)

    def test_rectangle(self):
        rect = Rectangle(3, 5)
        self.assertEqual(AreaAdapter(rect).area(), 15)

    def test_zero(self):
        rect = Rectangle(0, 2)
        self.assertEqual(AreaAdapter(rect).area(), 0)

    def test_call(self):
        rect = Mock(spec=Rectangle)
        rect.square.return_value = 12
        self.assertEqual(AreaAdapter(rect).area(), 12)
        rect.square.assert_called_once_with()


if __name__ == '__main__':
    unittest.main()
