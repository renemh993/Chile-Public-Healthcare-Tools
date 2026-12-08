import unittest
from ConfirmaBot.normalization import normalize_text, normalize_date_str, normalize_time_str


class NormalizationTests(unittest.TestCase):
    def test_text(self):
        self.assertEqual(normalize_text("  atención   dental "), "ATENCION DENTAL")

    def test_date(self):
        self.assertEqual(normalize_date_str("2026-12-08"), "08-12-2026")

    def test_time(self):
        self.assertEqual(normalize_time_str("08:30:00"), "08:30")


if __name__ == "__main__":
    unittest.main()
