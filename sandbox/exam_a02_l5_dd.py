from fractions import Fraction


def max_drawdown(prices: list) -> list:
    if not prices or any(p <= 0 for p in prices):
        raise ValueError("invalid prices")
    n = len(prices)
    # sufmin[i]: 位於 i 之後、價格最低者的最早索引
    sufmin = [None] * n
    for i in range(n - 2, -1, -1):
        j = i + 1
        nxt = sufmin[j]
        if nxt is not None and prices[nxt] < prices[j]:
            sufmin[i] = nxt
        else:
            sufmin[i] = j
    best = Fraction(0)
    bi = bj = None
    for i in range(n - 1):
        j = sufmin[i]
        if prices[j] < prices[i]:
            r = Fraction(prices[i] - prices[j]) / Fraction(prices[i])
            if r > best:
                best, bi, bj = r, i, j
    if bi is None:
        return [0.0, None, None]
    return [round(float(best), 6), bi, bj]
