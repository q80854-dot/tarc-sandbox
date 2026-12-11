def moving_average(values: list, window: int) -> list:
    if window < 1:
        raise ValueError("window must be >= 1")
    out = []
    for i in range(len(values)):
        if i + 1 < window:
            out.append(None)
            continue
        w = values[i + 1 - window : i + 1]
        if any(v is None for v in w):
            out.append(None)
        else:
            out.append(round(sum(w) / window, 6))
    return out
