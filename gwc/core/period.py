import re
from datetime import date, datetime, time, timedelta

ALIASES = {"today": "1d", "week": "1w", "month": "1m", "year": "1y"}
UNIT_DAYS = {"d": 1, "w": 7, "m": 30, "y": 365}
MIN_DATE = date(1971, 1, 1)
MAX_DATE = date(2099, 12, 31)

RELATIVE_RE = re.compile(r"([0-9]+)([dwmy])")
_DATE = r"([0-9]{2}\.[0-9]{2}\.[0-9]{4})"
RANGE_RE = re.compile(rf"{_DATE}-{_DATE}")


def parse_period(
    text: str, today: date | None = None
) -> tuple[datetime, datetime | None]:
    """Returns (since, until), when until=None means <up to the present moment>."""
    today = today or date.today()

    calendar_starts = {
        "week-curr": today - timedelta(days=today.weekday()),
        "month-curr": today.replace(day=1),
        "year-curr": today.replace(month=1, day=1),
    }
    if text in calendar_starts:
        return _start_of(calendar_starts[text]), None

    if match := RELATIVE_RE.fullmatch(ALIASES.get(text, text)):
        days = int(match[1]) * UNIT_DAYS[match[2]]
        if days == 0:
            raise ValueError("Period must be greater than 0")
        if days > (today - MIN_DATE).days:
            raise ValueError(f"Period is too long: {text}")
        return _start_of(today - timedelta(days=days - 1)), None

    if match := RANGE_RE.fullmatch(text):
        start, end = _parse_date(match[1]), _parse_date(match[2])
        if start > end:
            raise ValueError("Start date must be before end date.")
        return _start_of(start), datetime.combine(end, time(23, 59, 59))
    raise ValueError(
		f"Invalid period: {text!r}. Expected formats: week, month-curr, 30d, "
		"10.10.2026-01.01.2027"
	)


def _start_of(day: date) -> datetime:
    return datetime.combine(day, time.min)


def _parse_date(text: str) -> date:
    try:
        day = datetime.strptime(text, "%d.%m.%Y").date()
    except ValueError:
        raise ValueError(f"Invalid date: {text}") from None
    if not MIN_DATE <= day <= MAX_DATE:
        raise ValueError(
			f"Date out of range ({MIN_DATE.year}-{MAX_DATE.year}): {text!r}"
		)
    return day