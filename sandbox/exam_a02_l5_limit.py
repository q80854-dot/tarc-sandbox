from decimal import Decimal, InvalidOperation, ROUND_FLOOR, ROUND_CEILING


def _tick(p):
    if p < 10:
        return Decimal("0.01")
    if p < 50:
        return Decimal("0.05")
    if p < 100:
        return Decimal("0.1")
    if p < 500:
        return Decimal("0.5")
    if p < 1000:
        return Decimal("1")
    return Decimal("5")


def limit_prices(prev_close):
    try:
        d = Decimal(str(prev_close).strip())
    except InvalidOperation:
        raise ValueError("bad price")
    if not d.is_finite() or d <= 0:
        raise ValueError("bad price")
    hi = d * Decimal("1.1")
    lo = d * Decimal("0.9")
    th, tl = _tick(hi), _tick(lo)
    up = (hi / th).to_integral_value(rounding=ROUND_FLOOR) * th
    dn = (lo / tl).to_integral_value(rounding=ROUND_CEILING) * tl
    q = Decimal("0.01")
    return [format(up.quantize(q), "f"), format(dn.quantize(q), "f")]
