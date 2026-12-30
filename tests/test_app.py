import unittest

from app import disk_usage_percent


class TestDiskUsage(unittest.TestCase):

    def test_normal_usage(self):
        self.assertEqual(
            disk_usage_percent(75, 100),
            75.0
        )

    def test_zero_usage(self):
        self.assertEqual(
            disk_usage_percent(0, 100),
            0.0
        )

    def test_full_usage(self):
        self.assertEqual(
            disk_usage_percent(100, 100),
            100.0
        )

    def test_zero_total(self):
        with self.assertRaises(ValueError):
            disk_usage_percent(50, 0)

    def test_invalid_used_value(self):
        with self.assertRaises(ValueError):
            disk_usage_percent(120, 100)

    def test_negative_used(self):
        with self.assertRaises(ValueError):
            disk_usage_percent(-1, 100)

    def test_negative_total(self):
        with self.assertRaises(ValueError):
            disk_usage_percent(50, -100)

    def test_result_is_rounded(self):
        self.assertEqual(
            disk_usage_percent(1, 3),
            33.33
        )


if __name__ == "__main__":
    unittest.main()
