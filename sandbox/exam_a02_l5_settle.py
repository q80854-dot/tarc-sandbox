from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP


def settle_amount(ts_utc, qty, price, fee_bps):
    if qty < 1:
        raise ValueError("qty 必須 ≥ 1")
    when = datetime.fromisoformat(ts_utc.replace("Z", "+00:00"))
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    day = (when.astimezone(timezone.utc) + timedelta(hours=8)).date().isoformat()
    one = Decimal(1)
    gross = (Decimal(str(qty)) * Decimal(str(price))).quantize(one, rounding=ROUND_HALF_UP)
    fee = (gross * Decimal(str(fee_bps)) / Decimal(10000)).quantize(one, rounding=ROUND_HALF_UP)
    fee = max(fee, Decimal(20))
    return [day, int(gross), int(fee), int(gross + fee)]
