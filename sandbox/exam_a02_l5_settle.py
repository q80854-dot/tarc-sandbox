from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP

_TPE = timezone(timedelta(hours=8))


def _r(x):
    return int(x.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def settle_amount(ts_utc, qty, price, fee_bps):
    if qty < 1:
        raise ValueError("qty 必須 ≥ 1")
    when = datetime.fromisoformat(ts_utc.replace("Z", "+00:00"))
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    day = when.astimezone(_TPE).date().isoformat()
    gross = _r(Decimal(str(qty)) * Decimal(str(price)))
    fee = max(_r(Decimal(gross) * Decimal(str(fee_bps)) / Decimal(10000)), 20)
    return [day, gross, fee, gross + fee]
