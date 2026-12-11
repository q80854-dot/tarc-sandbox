def read_rows(text: str) -> list:
    if text.startswith("﻿"):
        text = text[1:]
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if not lines:
        return []
    header = [h.strip() for h in lines[0].split(",")]
    rows = []
    for ln in lines[1:]:
        vals = [v.strip() for v in ln.split(",")]
        vals = (vals + [""] * len(header))[: len(header)]
        rows.append(dict(zip(header, vals)))
    return rows
