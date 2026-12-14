def merge_intervals(intervals):
    items = []
    for iv in intervals:
        s, e = iv[0], iv[1]
        if s >= e:
            raise ValueError("s must be < e")
        items.append((s, e))
    items.sort()
    out = []
    for s, e in items:
        if out and s <= out[-1][1]:
            if e > out[-1][1]:
                out[-1][1] = e
        else:
            out.append([s, e])
    return out
