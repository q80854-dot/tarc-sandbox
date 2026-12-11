from datetime import date, timedelta


def trading_days(start: str, end: str, holidays: list) -> int:
    s = date.fromisoformat(start)
    e = date.fromisoformat(end)
    if s > e:
        return 0
    total = (e - s).days + 1
    full, rem = divmod(total, 7)
    count = full * 5
    for k in range(rem):
        if (s + timedelta(days=full * 7 + k)).weekday() < 5:
            count += 1
    for h in {date.fromisoformat(x) for x in holidays}:
        if s <= h <= e and h.weekday() < 5:
            count -= 1
    return count
