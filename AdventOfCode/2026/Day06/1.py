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
            g.setdefault(a, set()).add(v)
            g.setdefault(v, set()).add(a)

    edges = []
    for k, val in g.items():
        if len(val) == 2:
            edges.append(k)

    q = deque()
    q.extend(v for v in edges)
    seen = set()
    ans = 0
    while q:
        v = q.popleft()
        if v in seen:
            continue
        seen.add(v)
        ans = v
        for u in g[v]:
            q.append(u)
    print(ans)


if __name__ == "__main__":
    main()
