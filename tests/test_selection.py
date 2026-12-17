import random
import unittest

from calc.selection import partition, statistic


class StatisticTests(unittest.TestCase):
    def test_example(self):
        for k, expected in ((1, 11), (4, 35), (9, 87)):
            with self.subTest(k=k):
                values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
                self.assertEqual(statistic(values, k, seed=1), expected)

    def test_duplicates(self):
        self.assertEqual(statistic([5, 2, 2, 9], 2, seed=1), 2)

    def test_invalid_rank(self):
        for k in (0, -1, 4, 1.5, True):
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    statistic([1, 2, 3], k)

    def test_empty(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_all_ranks(self):
        samples = [[7], [3, 1], [-5, 0, 3], [5, -1, 2, 2], [4, 4, 4], [5, 4, 3, 2, 1]]
        for original in samples:
            expected = sorted(original)
            for k in range(1, len(original) + 1):
                for seed in (1, 2, 42):
                    with self.subTest(original=original, k=k, seed=seed):
                        values = original.copy()
                        self.assertEqual(statistic(values, k, seed), expected[k - 1])
                        self.assertEqual(sorted(values), expected)

    def test_partition(self):
        values = [99, 2, 4, 2, -1, -99]
        position = partition(values, 1, 4, random.Random(1))
        pivot = values[position]
        self.assertTrue(all(x <= pivot for x in values[1:position]))
        self.assertTrue(all(x > pivot for x in values[position + 1:5]))
        self.assertEqual((values[0], values[-1]), (99, -99))
