def char_count(text: str) -> int:
    return sum(1 for c in text if not c.isspace())
