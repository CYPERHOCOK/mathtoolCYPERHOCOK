import unittest

from calc.equation import solve


class EquationTests(unittest.TestCase):
    def test_two_roots(self):
        kind, discriminant, roots = solve(1, -3, 2)
        self.assertEqual(kind, "квадратное")
        self.assertEqual(discriminant, 1)
        self.assertCountEqual(roots, [1, 2])
