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

infile = sys.argv[1] if len(sys.argv) >= 2 else "A.in"
G = open(infile).read().strip()
G = G.split("\n\n\n")
grids = {}
for grid in G:
    grid = grid.split("\n\n")
    room = grid[0][6]
    rec = grid[1].split("\n")
    mun = grid[2].split("\n")
    grids[room] = (rec, mun)
grid = grids["T"][0]
INDEX = {"W": 0, "E": 1, "N": 2, "S": 3}
points = [
    (len(grid) // 2, 0),  # W
    (len(grid) // 2, len(grid) - 1),  # E
    (0, len(grid) // 2),  # N
    (len(grid) - 1, len(grid) // 2),  # S
]
connections = {}
for name, gds in grids.items():
    grid = gds[1]
    R = len(grid)
    C = len(grid[0])
    conns = {}
    for i, sp in enumerate(points):
        q = deque()
        q.append((sp, 0))
        seen = set()
        while q:
            top, d = q.popleft()
            if top in seen:
                continue
            seen.add(top)
            r, c = top
            if grid[r][c] == "#":
                continue
            if top in points and top != sp:
                ind = points.index(top)
                conns.setdefault(i, set()).add((ind, d))
                conns.setdefault(ind, set()).add((i, d))
            for dr, dc in GRID_MOVES:
                rr, cc = r + dr, c + dc
                if rr < 0 or rr >= R or cc < 0 or cc >= C:
                    continue
                q.append(((rr, cc), d + 1))
    connections[name] = conns


MOVES = [(0, -1), (0, 1), (-1, 0), (1, 0)]
steps = 8 + 1
mid = R // 2
ends = [(mid, 0), (mid, R - 1), (0, mid), (R - 1, mid)]


def lift(connections):
    new = {}
    for name, (rec, _) in grids.items():
        new[name] = {}
        for p in range(4):
            seen = set()
            best = {}
            pq = [(0, points[p][0], points[p][1], p)]
            while pq:
                d, r, c, dir = heapq.heappop(pq)
                if (r, c, dir) in seen:
                    continue
                seen.add((r, c, dir))
                if dir not in connections[rec[r][c]]:
                    continue
                for next, cost in connections[rec[r][c]][dir]:
                    dr, dc = MOVES[next]
                    rr, cc = r + dr, c + dc
                    if rr < 0 or rr >= R or cc < 0 or cc >= C:
                        if (r, c) == ends[next] and next != p:
                            best[next] = min(best.get(next, inf), d + cost)
                        continue
                    heapq.heappush(pq, (d + cost + 1, rr, cc, next ^ 1))
            if best:
                new[name][p] = set(best.items())
    return new


for step in range(steps):
    connections = lift(connections)
for exit, d in connections["T"][0]:
    if exit == 1:
        print(d)
