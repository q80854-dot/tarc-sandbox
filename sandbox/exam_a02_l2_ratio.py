import re

_RE = re.compile(r"(-?[0-9]+)\s*/\s*(-?[0-9]+)")


def parse_ratio(text: str) -> float:
    if not isinstance(text, str):
        raise ValueError("bad input")
    m = _RE.fullmatch(text.strip())
    if not m:
        raise ValueError("bad format")
    a, b = int(m.group(1)), int(m.group(2))
    if b == 0:
        raise ValueError("division by zero")
    return a / b
