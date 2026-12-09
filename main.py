"""Shortest-path solver: one Dijkstra run per distinct query source.

Reads a single case from /input/<id>.in (or $MAKEFUN_INPUT_DIR) and writes
one exact integer answer per query line to /output/<id>.out.

Approach, tuned for CPU time rather than brevity:
  * Parse the whole file at once as bytes -> ints (C-speed split + map).
  * Group queries by source, then by target, so each distinct source is
    searched once and duplicate (s, t) pairs are answered together.
  * Dijkstra from a source with a binary heap, stopping the moment every
    target asked from that source has been settled (its popped distance is
    final, so no work is done past the last needed target).
  * Adjacency in CSR form: flat `to` / `weight` arrays plus per-node
    offsets, built by counting sort.  No per-edge tuple objects, and the
    inner loop is plain list indexing.
  * All weights are exact Python ints, so answers above 2**53 stay exact.
    Infinity is 2**62, far above any reachable path total (<= 24999 * 10**12).
  * Degenerate cases short-circuit: no edges at all, a source with no
    outgoing edge, or a source whose only queries are s == t.
"""

import os
from heapq import heappop, heappush
from itertools import accumulate

INF = 1 << 62


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = os.listdir(in_dir)[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(os.path.join(in_dir, in_name), "rb") as f:
        nums = list(map(int, f.read().split()))

    n = nums[0]
    m = nums[1]
    q = nums[2]
    ans = [-1] * q

    base = 3 + 3 * m  # index in nums where the queries start

    if m == 0:
        # No edges: only s == t is reachable, with distance 0.
        for i in range(q):
            if nums[base + 2 * i] == nums[base + 2 * i + 1]:
                ans[i] = 0
        _write(out_dir, stem, ans)
        return

    # CSR adjacency: off[u]..off[u+1] indexes u's outgoing edges in the
    # flat toa / wa arrays.  Slices are built in C; the counting and the
    # fill are the only Python loops over the edges.
    end = 3 + 3 * m
    us = nums[3:end:3]
    cnt = [0] * (n + 1)
    for u in us:
        cnt[u + 1] += 1
    off = list(accumulate(cnt))
    toa = [0] * m
    wa = [0] * m
    cur = off[:-1]
    for u, v, w in zip(us, nums[4:end:3], nums[5:end:3]):
        p = cur[u]
        toa[p] = v
        wa[p] = w
        cur[u] = p + 1

    # Group query indices by source, then by target.
    by_source = {}
    for i in range(q):
        s = nums[base + 2 * i]
        t = nums[base + 2 * i + 1]
        d = by_source.get(s)
        if d is None:
            by_source[s] = {t: [i]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [i]
            else:
                lst.append(i)

    push = heappush
    pop = heappop

    for s, targets in by_source.items():
        # s == t answers itself, no search needed for it.
        self_idx = targets.get(s)
        if self_idx is not None:
            for i in self_idx:
                ans[i] = 0
            if len(targets) == 1:
                continue
        if off[s] == off[s + 1]:
            continue  # nothing leaves s; every other target is -1

        rem = set(targets)
        rem.discard(s)
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            if u in rem:
                rem.remove(u)
                if not rem:
                    break
            for ei in range(off[u], off[u + 1]):
                v = toa[ei]
                nd = du + wa[ei]
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        for t, idxs in targets.items():
            if t == s:
                continue
            d = dist[t]
            if d != INF:
                for i in idxs:
                    ans[i] = d

    _write(out_dir, stem, ans)


def _write(out_dir, stem, ans):
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write("\n".join(map(str, ans)).encode())
        f.write(b"\n")


if __name__ == "__main__":
    main()
