from collections import OrderedDict


def lru_ttl(ops: list, capacity: int, ttl: int) -> list:
    cache = OrderedDict()  # key -> (value, written)
    res = []
    for op in ops:
        if op[0] == "get":
            _, t, k = op
            if k in cache:
                v, w = cache[k]
                if t - w >= ttl:
                    del cache[k]
                    res.append(None)
                else:
                    cache.move_to_end(k)
                    res.append(v)
            else:
                res.append(None)
        else:
            _, t, k, v = op
            if k in cache:
                cache[k] = (v, t)
                cache.move_to_end(k)
            else:
                for kk in [x for x, (_, w) in cache.items() if t - w >= ttl]:
                    del cache[kk]
                if capacity <= 0:
                    continue
                while len(cache) >= capacity:
                    cache.popitem(last=False)
                cache[k] = (v, t)
    return res
