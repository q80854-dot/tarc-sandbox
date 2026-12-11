from decimal import Decimal, ROUND_HALF_UP, InvalidOperation


def round_money(amount: str) -> str:
    try:
        d = Decimal(str(amount).strip())
    except (InvalidOperation, ValueError):
        raise ValueError("invalid amount")
    if not d.is_finite():
        raise ValueError("not finite")
    q = d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if q == 0:
        q = Decimal("0.00")
    return format(q, "f")
