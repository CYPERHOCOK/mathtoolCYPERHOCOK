import unittest

from calc.arrays import binary_search


class SearchTests(unittest.TestCase):
    def test_first_index(self):
        self.assertEqual(binary_search([1, 3, 5], 1), 0)

    def test_duplicates(self):
        values = [1, 3, 8, 8, 8, 10]
        index = binary_search(values, 8)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 8)

    def test_missing(self):
        self.assertIsNone(binary_search([1, 3, 5], 4))
