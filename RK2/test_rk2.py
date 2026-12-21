import unittest

from rk2 import houses, streets, links, query_e1, query_e2, query_e3


class TestQueries(unittest.TestCase):
    def test_e1_streets_with_houses(self):
        expected = {
            'Лесная улица': ['Астра', 'Берёза'],
            'улица Садовая': ['Сосна'],
        }
        self.assertEqual(query_e1(streets, houses), expected)

    def test_e2_average_area(self):
        expected = [
            ('Мирный переулок', 95.00),
            ('улица Садовая', 130.00),
            ('Лесная улица', 138.38),
        ]
        self.assertEqual(query_e2(streets, houses), expected)

    def test_e3_houses_on_multiple_streets(self):
        expected = {
            'Астра': ['Лесная улица', 'улица Садовая'],
            'Атлас': ['Мирный переулок'],
        }
        self.assertEqual(query_e3(streets, houses, links), expected)


if __name__ == '__main__':
    unittest.main(verbosity=2)
