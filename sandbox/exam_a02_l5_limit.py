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
    except (InvalidOperation, ValueError):
        raise ValueError("invalid")
    if not d.is_finite() or d <= 0:
        raise ValueError("invalid")
    up = d * Decimal("1.1")
    dn = d * Decimal("0.9")
    tu, td = _tick(up), _tick(dn)
    hi = (up / tu).to_integral_value(rounding=ROUND_FLOOR) * tu
    lo = (dn / td).to_integral_value(rounding=ROUND_CEILING) * td
    q = Decimal("0.01")
    return [format(hi.quantize(q), "f"), format(lo.quantize(q), "f")]
