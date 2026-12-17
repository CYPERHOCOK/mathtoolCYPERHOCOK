import unittest

from calc.sorting import METHODS


class SortingTests(unittest.TestCase):
    def test_all_methods(self):
        samples = [[7], [4, 2, 4, 1], [-3, 0, 5], [5, 0, -3]]
        for name, method in METHODS.items():
            for descending in (False, True):
                for original in samples:
                    with self.subTest(method=name, descending=descending, original=original):
                        values = original.copy()
                        self.assertIsNone(method(values, descending))
                        self.assertEqual(values, sorted(original, reverse=descending))
