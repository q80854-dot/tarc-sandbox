import heapq


def topo_order(tasks, deps):
    names = set(tasks)
    edges = set()
    for d in deps:
        a, b = d[0], d[1]
        if a not in names or b not in names:
            raise ValueError("unknown task")
        edges.add((a, b))
    indeg = {t: 0 for t in names}
    adj = {t: [] for t in names}
    for a, b in edges:
        # a 要在 b 之後：b -> a
        adj[b].append(a)
        indeg[a] += 1
    heap = [t for t in names if indeg[t] == 0]
    heapq.heapify(heap)
    out = []
    while heap:
        t = heapq.heappop(heap)
        out.append(t)
        for n in adj[t]:
            indeg[n] -= 1
            if indeg[n] == 0:
                heapq.heappush(heap, n)
    if len(out) != len(names):
        raise ValueError("cycle")
    return out
