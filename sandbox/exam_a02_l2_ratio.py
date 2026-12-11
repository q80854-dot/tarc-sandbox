import re

_RE = re.compile(r"\s*(-?[0-9]+)\s*/\s*(-?[0-9]+)\s*")


def parse_ratio(text: str) -> float:
    if not isinstance(text, str):
        raise ValueError("invalid")
    m = _RE.fullmatch(text)
    if not m:
        raise ValueError("invalid ratio")
    a, b = int(m.group(1)), int(m.group(2))
    if b == 0:
        raise ValueError("division by zero")
    return a / b
