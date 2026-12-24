"""age_string: the "Uptime" years/months/days line."""

import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from update_neofetch import age_string  # noqa: E402

ORDINARY = [
    (date(1998, 12, 7), date(1998, 12, 7), "0 years, 0 months, 0 days"),
    (date(1998, 12, 7), date(2026, 12, 17), "28 years, 0 months, 10 days"),
    (date(1998, 12, 7), date(2026, 12, 6), "27 years, 11 months, 29 days"),
    (date(2026, 1, 15), date(2026, 3, 10), "0 years, 1 months, 23 days"),
    (date(2025, 12, 20), date(2026, 1, 5), "0 years, 0 months, 16 days"),
]

# Borrowing from a short month used to give negative days.
MONTH_END = [
    (date(2026, 1, 31), date(2026, 3, 1), "0 years, 1 months, 1 days"),
    (date(2026, 1, 30), date(2026, 3, 1), "0 years, 1 months, 1 days"),
    (date(2024, 1, 31), date(2024, 3, 1), "0 years, 1 months, 1 days"),
    (date(2026, 3, 31), date(2026, 5, 1), "0 years, 1 months, 1 days"),
    (date(2024, 2, 29), date(2025, 2, 28), "1 years, 0 months, 0 days"),
    (date(2026, 1, 31), date(2026, 2, 27), "0 years, 0 months, 27 days"),
    (date(2026, 1, 31), date(2026, 2, 28), "0 years, 1 months, 0 days"),
    (date(2024, 1, 31), date(2024, 2, 29), "0 years, 1 months, 0 days"),
    (date(2024, 2, 29), date(2025, 3, 1), "1 years, 0 months, 1 days"),
]


class AgeStringTests(unittest.TestCase):
    def test_ordinary_spans(self):
        for start, end, expected in ORDINARY:
            with self.subTest(start=start, end=end):
                self.assertEqual(age_string(start, end), expected)

    def test_month_end_starts_never_give_negative_days(self):
        for start, end, expected in MONTH_END:
            with self.subTest(start=start, end=end):
                self.assertEqual(age_string(start, end), expected)

    def test_days_stay_in_range_for_every_end_date(self):
        start = date(2020, 1, 31)
        for offset in range(800):
            end = date.fromordinal(start.toordinal() + offset)
            text = age_string(start, end)
            days = int(text.split(", ")[2].split()[0])
            with self.subTest(end=end):
                self.assertTrue(0 <= days <= 30, text)


if __name__ == "__main__":
    unittest.main()
