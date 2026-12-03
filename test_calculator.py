import unittest

from calculator import add, divide, get_average, find_max


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(10, 5), 15)
        self.assertEqual(add(-3, 8), 5)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5.0)
        self.assertEqual(divide(-9, 3), -3.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_average(self):
        self.assertEqual(get_average([10, 20, 30, 40]), 25.0)
        self.assertEqual(get_average([-10, -20, -30]), -20.0)

    def test_average_empty(self):
        with self.assertRaises(ValueError):
            get_average([])

    def test_find_max(self):
        self.assertEqual(find_max([-10, -20, -5]), -5)
        self.assertEqual(find_max([0, 12, 3]), 12)

    def test_find_max_empty(self):
        with self.assertRaises(ValueError):
            find_max([])


if __name__ == "__main__":
    unittest.main()
