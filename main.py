import os
import sys
from heapq import heappush, heappop

INF = 10 ** 18


def dijkstra_plain(n, adj, s, want, ans):
    dist = [INF] * n
    dist[s] = 0
    heap = [(0, s)]
    push = heappush
    pop = heappop
    left = len(want)
    while heap and left:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        if u in want:
            a = str(d)
            for qi in want.pop(u):
                ans[qi] = a
            left -= 1
            if left == 0:
                return
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd, v))


def dijkstra_dial(n, adj, s, want, ans, cmax):
    dist = [INF] * n
    done = bytearray(n)
    dist[s] = 0
    size = cmax + 1
    buckets = [[] for _ in range(size)]
    buckets[0].append(s)
    pending = 1
    cur = 0
    left = len(want)
    while pending:
        b = buckets[cur % size]
        while b:
            u = b.pop()
            pending -= 1
            if done[u] or dist[u] != cur:
                continue
            done[u] = 1
            if u in want:
                a = str(cur)
                for qi in want.pop(u):
                    ans[qi] = a
                left -= 1
                if left == 0:
                    return
            for v, w in adj[u]:
                nd = cur + w
                if nd < dist[v]:
                    dist[v] = nd
                    buckets[nd % size].append(v)
                    pending += 1
        cur += 1


def main():
    argv = sys.argv
    if len(argv) >= 3:
        in_path = argv[1]
        out_path = argv[2]
    else:
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        name = os.listdir(in_dir)[0]
        in_path = os.path.join(in_dir, name)
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, os.path.splitext(name)[0] + ".out")
    data = open(in_path, "rb").read().split()
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    adj = [[] for _ in range(n)]
    maxw = 0
    i = 3
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        adj[u].append((v, w))
        if w > maxw:
            maxw = w
    ans = ["-1"] * q
    by_src = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            ans[qi] = "0"
            continue
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)
    if maxw <= 2:
        for s, want in by_src.items():
            dijkstra_dial(n, adj, s, want, ans, maxw)
    else:
        for s, want in by_src.items():
            dijkstra_plain(n, adj, s, want, ans)
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write("\n".join(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
