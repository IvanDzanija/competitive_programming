from functools import cache, cached_property
from collections import deque, Counter, OrderedDict
from itertools import *
from math import *
import sys
import heapq
from copy import deepcopy
from dataclasses import dataclass
import re
from builtins import pow

GRID_MOVES = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def main():
    infile = sys.argv[1] if len(sys.argv) >= 2 else "A.in"
    G = open(infile).read().strip()
    G = G.split("\n")
    g = {}
    for r in G:
        a = r.split("-")[0]
        b = r.split("-")[1]
        b = b.split(",")
        for v in b:
            g.setdefault(int(a), set()).add(int(v))
            g.setdefault(int(v), set()).add(int(a))

    edges = []
    for k, val in g.items():
        if len(val) == 2:
            edges.append(k)
    q = deque()
    q.append((2026, 0))
    seen = set()
    dist = [0] * 3
    edist = [0] * 4
    while q:
        v, d = q.popleft()
        if v in seen:
            continue
        seen.add(v)
        if v <= 3:
            dist[v - 1] = d
        if v in edges:
            edist[edges.index(v)] = d
        for u in g[v]:
            q.append((u, d + 1))
    fposs = []
    for x in range(80 * 2):
        for y in range(80 * 2):
            if (
                abs(47 - x) + abs(30 - y) == dist[0]
                and abs(29 - x) + abs(59 - y) == dist[1]
                and abs(56 - x) + abs(35 - y) == dist[2]
            ):
                fposs.append((x, y))

    cdists = []
    for edge in edges:
        q = deque()
        q.append((edge, 0))
        seen = set()
        cdist = [0] * 3
        while q:
            v, d = q.popleft()
            if v in seen:
                continue
            seen.add(v)
            if v <= 3:
                cdist[v - 1] = d
            for u in g[v]:
                q.append((u, d + 1))
        cdists.append(cdist)

    for x in range(80 * 2):
        for y in range(80 * 2):
            ce = [(x, y), (x + 40, y), (x, y + 40), (x + 40, y + 40)]
            for perm in permutations(ce):
                ok = True
                for i in range(4):
                    if not (
                        abs(perm[i][0] - 47) + abs(perm[i][1] - 30) == cdists[i][0]
                        and abs(perm[i][0] - 29) + abs(perm[i][1] - 59) == cdists[i][1]
                        and abs(perm[i][0] - 56) + abs(perm[i][1] - 35) == cdists[i][2]
                    ):
                        ok = False
                if ok:
                    for x, y in fposs:
                        if all(
                            abs(x - perm[i][0]) + abs(y - perm[i][1]) == edist[i]
                            for i in range(4)
                        ):
                            print(f"{x},{y}")


if __name__ == "__main__":
    main()
