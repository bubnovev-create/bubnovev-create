import unittest
from budget import estimate, report


class BudgetTests(unittest.TestCase):
    def test_sample(self):
        result = report(1000, (100, 160, 3600), (300, 140, 1600))
        self.assertIn("520,000 kB total, 520.0 kB per visit, 3,760 kB", result)
        self.assertIn("620,000 kB total, 620.0 kB per visit, 1,740 kB", result)

    def test_change_in_opens(self):
        self.assertLess(estimate(1000, 127, 160, 3600), 620000)
        self.assertGreater(estimate(1000, 128, 160, 3600), 620000)

    def test_eager_load(self):
        self.assertEqual(estimate(1000, 0, 3760, 0), estimate(1000, 1000, 160, 3600))

    def test_bounds(self):
        for values in ((0, 0, 1, 1), (5, 6, 1, 1), (5, -1, 1, 1), (1, 0, -1, 1), (1, 0, 1, -1)):
            with self.subTest(values=values), self.assertRaises(ValueError):
                estimate(*values)


if __name__ == "__main__":
    unittest.main()
