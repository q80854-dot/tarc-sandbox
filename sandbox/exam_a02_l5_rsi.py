def wilder_rsi(closes, n):
    if n < 1:
        raise ValueError("n < 1")
    out = [None] * len(closes)
    if len(closes) <= n:
        return out
    gains = []
    losses = []
    for i in range(1, len(closes)):
        c = closes[i] - closes[i - 1]
        gains.append(c if c > 0 else 0.0)
        losses.append(-c if c < 0 else 0.0)

    def rsi(ag, al):
        if al == 0:
            return 100.0 if ag > 0 else 50.0
        return round(100 - 100 / (1 + ag / al), 4)

    ag = sum(gains[:n]) / n
    al = sum(losses[:n]) / n
    out[n] = rsi(ag, al)
    for i in range(n + 1, len(closes)):
        ag = (ag * (n - 1) + gains[i - 1]) / n
        al = (al * (n - 1) + losses[i - 1]) / n
        out[i] = rsi(ag, al)
    return out
