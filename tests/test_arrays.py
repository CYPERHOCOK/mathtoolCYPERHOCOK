import unittest

from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):
    def test_composition(self):
        for original in ([], [7], [3, 3, 3], [2, 2, -1, 5]):
            with self.subTest(original=original):
                values = original.copy()
                self.assertIsNone(shuffle(values, seed=1))
                self.assertEqual(len(values), len(original))
                self.assertCountEqual(values, original)

    def test_same_seed(self):
        first = [1, 2, 3, 4, 5]
        second = first.copy()
        shuffle(first, seed=42)
        shuffle(second, seed=42)
        self.assertEqual(first, second)
