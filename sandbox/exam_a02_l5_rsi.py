def wilder_rsi(closes, n):
    if n < 1:
        raise ValueError("n must be >= 1")
    out = [None] * len(closes)
    if len(closes) < n + 1:
        return out
    gains = [0.0] * len(closes)
    losses = [0.0] * len(closes)
    for i in range(1, len(closes)):
        d = closes[i] - closes[i - 1]
        if d > 0:
            gains[i] = d
        else:
            losses[i] = -d
    ag = sum(gains[1:n + 1]) / n
    al = sum(losses[1:n + 1]) / n

    def rsi(g, l):
        if l == 0:
            return 100.0 if g > 0 else 50.0
        return round(100 - 100 / (1 + g / l), 4)

    out[n] = rsi(ag, al)
    for i in range(n + 1, len(closes)):
        ag = (ag * (n - 1) + gains[i]) / n
        al = (al * (n - 1) + losses[i]) / n
        out[i] = rsi(ag, al)
    return out
