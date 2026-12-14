from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, localcontext


def round_money(amount):
    if not isinstance(amount, str):
        raise ValueError("需為字串")
    try:
        d = Decimal(amount.strip())
    except InvalidOperation:
        raise ValueError("不是數字")
    if not d.is_finite():
        raise ValueError("不是有限數字")
    with localcontext() as ctx:
        ctx.prec = max(60, len(d.as_tuple().digits) + 10)
        q = d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if q == 0:
        q = Decimal("0.00")
    return format(q, "f")
