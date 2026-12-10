def read_rows(text: str) -> list:
    if text.startswith("﻿"):
        text = text[1:]
    lines = [l for l in text.splitlines() if l.strip()]
    if not lines:
        return []
    header = [h.strip() for h in lines[0].split(",")]
    rows = []
    for line in lines[1:]:
        vals = [v.strip() for v in line.split(",")]
        vals = (vals + [""] * len(header))[: len(header)]
        rows.append(dict(zip(header, vals)))
    return rows
