from collections import OrderedDict


def lru_ttl(ops, capacity, ttl):
    cache = OrderedDict()  # key -> (value, 寫入時間)
    res = []
    for op in ops:
        if op[0] == "put":
            _, t, k, v = op
            if k in cache:
                cache[k] = (v, t)
                cache.move_to_end(k)
            else:
                for kk in [x for x, (_, w) in cache.items() if t - w >= ttl]:
                    del cache[kk]
                while capacity > 0 and len(cache) >= capacity:
                    cache.popitem(last=False)
                if capacity > 0:
                    cache[k] = (v, t)
        else:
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
    return res
