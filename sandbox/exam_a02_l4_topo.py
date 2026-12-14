import heapq


def topo_order(tasks, deps):
    names = set(tasks)
    edges = set()
    for d in deps:
        a, b = d[0], d[1]
        if a not in names or b not in names:
            raise ValueError("依賴提到不存在的任務")
        edges.add((a, b))
    indeg = {t: 0 for t in names}
    nxt = {t: [] for t in names}
    for a, b in edges:
        # a 在 b 之後做：b 先
        nxt[b].append(a)
        indeg[a] += 1
    heap = [t for t in names if indeg[t] == 0]
    heapq.heapify(heap)
    out = []
    while heap:
        t = heapq.heappop(heap)
        out.append(t)
        for u in nxt[t]:
            indeg[u] -= 1
            if indeg[u] == 0:
                heapq.heappush(heap, u)
    if len(out) != len(names):
        raise ValueError("循環依賴")
    return out
