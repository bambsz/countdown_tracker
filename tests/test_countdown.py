import unittest
from datetime import date

from countdown import calculate, Countdown, day_word


class CountdownTests(unittest.TestCase):
    def test_reference_date(self):
        self.assertEqual(calculate(date(2026, 12, 26)),
                         Countdown(129, 18, 3, 87))

    def test_target_day(self):
        self.assertEqual(calculate(date(2027, 5, 4)), Countdown(0, 0, 0, 0))

    def test_after_target(self):
        self.assertEqual(calculate(date(2027, 5, 5)), Countdown(0, 0, 0, 0))

    def test_public_holidays_and_weekend(self):
        self.assertEqual(calculate(date(2027, 4, 30)), Countdown(4, 0, 4, 1))

    def test_may_3_is_not_working_day(self):
        self.assertEqual(calculate(date(2027, 5, 3)), Countdown(1, 0, 1, 0))

    def test_exact_week(self):
        self.assertEqual(calculate(date(2027, 4, 27)), Countdown(7, 1, 0, 4))

    def test_easter_monday(self):
        earlier = calculate(date(2027, 3, 29))
        later = calculate(date(2027, 3, 30))
        self.assertEqual(earlier.working_days, later.working_days)

    def test_day_word(self):
        self.assertEqual(day_word(1), "dzień")
        self.assertEqual(day_word(2), "dni")


if __name__ == "__main__":
    unittest.main()
