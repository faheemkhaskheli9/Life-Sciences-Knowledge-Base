import unittest
from simulation import ndvi, aggregate


class NDVITests(unittest.TestCase):
    def test_ratio(self):
        self.assertAlmostEqual(ndvi(.6, .2), .5)
        self.assertEqual(ndvi(1, 0), 1)
        self.assertEqual(ndvi(0, 1), -1)

    def test_masks(self):
        self.assertIsNone(ndvi(None, None, False))
        self.assertIsNone(ndvi(0, 0))

    def test_aggregation(self):
        rows = aggregate([("a", .6, .2, True), ("a", 0, 0, True),
                          ("a", None, None, False), ("b", None, None, False)])
        self.assertEqual(rows[0]["valid_samples"], 1)
        self.assertAlmostEqual(rows[0]["coverage_fraction"], 1/3)
        self.assertAlmostEqual(rows[0]["mean_ndvi"], .5)
        self.assertIsNone(rows[1]["mean_ndvi"])
        self.assertEqual(rows[1]["coverage_fraction"], 0)

    def test_validation(self):
        for n, r in ((-1, .2), (1.2, .2), (float("inf"), .2), (None, .2)):
            with self.assertRaises(ValueError):
                ndvi(n, r)
        with self.assertRaises(ValueError):
            ndvi(.2, .2, 1)


if __name__ == "__main__":
    unittest.main()
