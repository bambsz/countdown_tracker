"""Calendar countdown for 4 May 2027; independent of Kivy."""
from dataclasses import dataclass
from datetime import date, timedelta

TARGET_DATE = date(2027, 5, 4)

# Polish public holidays in the supported countdown period (2026–2027).
# Dates of movable feasts: Easter, Easter Monday, Pentecost, Corpus Christi.
_FIXED_HOLIDAYS = (
    (1, 1), (1, 6), (5, 1), (5, 3), (8, 15),
    (11, 1), (11, 11), (12, 24), (12, 25), (12, 26),
)
_MOVABLE_HOLIDAYS = {
    2026: ((4, 5), (4, 6), (5, 24), (6, 4)),
    2027: ((3, 28), (3, 29), (5, 16), (5, 27)),
}
HOLIDAYS = frozenset(
    date(year, month, day)
    for year, movable in _MOVABLE_HOLIDAYS.items()
    for month, day in _FIXED_HOLIDAYS + movable
)


@dataclass(frozen=True)
class Countdown:
    days: int
    weeks: int
    extra_days: int
    working_days: int


def calculate(today: date | None = None) -> Countdown:
    """Count calendar days from today up to, but not including, target day.

    Working days are Mon–Fri excluding Polish statutory holidays.
    Employer-specific days off are intentionally not included.
    """
    if today is None:
        today = date.today()
    days = max(0, (TARGET_DATE - today).days)
    weeks, extra_days = divmod(days, 7)
    working_days = 0
    for offset in range(days):
        current = today + timedelta(days=offset)
        if current.weekday() < 5 and current not in HOLIDAYS:
            working_days += 1
    return Countdown(days, weeks, extra_days, working_days)


def day_word(number: int) -> str:
    return "dzień" if number == 1 else "dni"
