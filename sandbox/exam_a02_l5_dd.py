from fractions import Fraction


def max_drawdown(prices):
    if not prices or any(p <= 0 for p in prices):
        raise ValueError("invalid prices")
    peak_i = 0
    best = Fraction(0)
    bp = bl = None
    for j, p in enumerate(prices):
        if p > prices[peak_i]:
            peak_i = j
        pk = Fraction(prices[peak_i])
        dd = (pk - Fraction(p)) / pk
        if dd > best:
            best, bp, bl = dd, peak_i, j
    if bp is None:
        return [0.0, None, None]
    return [round(float(best), 6), bp, bl]
