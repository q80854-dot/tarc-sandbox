from datetime import date, timedelta


def trading_days(start: str, end: str, holidays: list) -> int:
    s = date.fromisoformat(start)
    e = date.fromisoformat(end)
    if s > e:
        return 0
    hs = {date.fromisoformat(h) for h in holidays}
    n = 0
    d = s
    while d <= e:
        if d.weekday() < 5 and d not in hs:
            n += 1
        d += timedelta(days=1)
    return n
