def max_drawdown(prices):
    if not prices:
        raise ValueError("empty")
    for p in prices:
        if p <= 0:
            raise ValueError("price <= 0")
    peak_i = 0
    best = 0.0
    bh = bl = None
    for i, p in enumerate(prices):
        if p > prices[peak_i]:
            peak_i = i
            continue
        dd = (prices[peak_i] - p) / prices[peak_i]
        if dd > best + 1e-12:
            best, bh, bl = dd, peak_i, i
    if bh is None:
        return [0.0, None, None]
    return [round(best, 6), bh, bl]
