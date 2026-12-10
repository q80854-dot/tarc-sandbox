def max_drawdown(prices: list) -> list:
    if not prices or any(p <= 0 for p in prices):
        raise ValueError("invalid prices")
    peak_i = 0
    best = 0.0
    bh = bl = None
    for i, p in enumerate(prices):
        if p > prices[peak_i]:
            peak_i = i
            continue
        dd = (prices[peak_i] - p) / prices[peak_i]
        if dd > best:
            best, bh, bl = dd, peak_i, i
    if bh is None:
        return [0.0, None, None]
    return [round(best, 6), bh, bl]
