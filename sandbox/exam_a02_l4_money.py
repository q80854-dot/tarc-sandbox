from decimal import Decimal, ROUND_HALF_UP, InvalidOperation


def round_money(amount: str) -> str:
    if not isinstance(amount, str):
        raise ValueError("bad amount")
    s = amount.strip()
    if "_" in s:
        raise ValueError("bad amount")
    try:
        d = Decimal(s)
    except (InvalidOperation, ValueError):
        raise ValueError("bad amount")
    if not d.is_finite():
        raise ValueError("bad amount")
    r = d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if r == 0:
        r = abs(r)
    return format(r, "f")
