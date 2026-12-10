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

sys.setrecursionlimit(20000)

# right, down, left, up
GRID_MOVES = [(0, 1), (1, 0), (0, -1), (-1, 0)]
MOVES = "RDLU"


# def move(grids, current_pos, mv, dist, ends):
#     new_pos = []
#     for i, grid in enumerate(grids):
#         R = len(grid)
#         C = len(grid[0])
#         r, c = current_pos[i]
#         if grid[r][c] == "S":
#             new_pos.append((r, c))
#             continue
#         dr, dc = GRID_MOVES[mv]
#         rr, cc = r + dr, c + dc
#         if rr < 0 or cc < 0 or rr >= R or cc >= C:
#             return
#         if grid[rr][cc] == "#":
#             new_pos.append((r, c))
#         else:
#             new_pos.append((rr, cc))
#     # print(current_pos)
#     # print(new_pos, mv)
#     assert len(new_pos) == len(current_pos)
#     key = frozenset(new_pos)
#     if key in memo and memo[key] < dist:
#         return
#     memo[key] = dist
#     # print(dist)
#
#     if all(new_pos[i] == ends[i] for i in range(len(ends))):
#         global res
#         res = min(res, dist)
#         print(dist)
#         return
#     # moves += MOVES[mv]
#     for i in range(len(GRID_MOVES)):
#         move(grids, new_pos, i, dist + 1, ends)

dmemo = {}


def get_max(starts, ends, grids, iter):
    if iter not in dmemo:
        dmemo[iter] = {}
        for i in range(len(starts)):
            dmemo[iter][i] = {}
    ret = 0
    for i, grid in enumerate(grids):
        R = len(grid)
        C = len(grid[0])
        q = deque()
        sr, sc = starts[i]
        if (sr, sc) in dmemo[iter][i]:
            ret = max(ret, dmemo[iter][i][(sr, sc)])

        q.append((sr, sc, 0))
        seen = set()
        while q:
            r, c, d = q.popleft()
            if (r, c) in seen or grid[r][c] == "#":
                continue
            seen.add((r, c))
            if (r, c) == ends[i]:
                dmemo[iter][i][(sr, sc)] = d
                ret = max(ret, d)
                break
            for dr, dc in GRID_MOVES:
                rr = r + dr
                cc = c + dc
                if r < 0 or r >= R or c < 0 or c >= C:
                    continue
                q.append((rr, cc, d + 1))
    return ret


infile = sys.argv[1] if len(sys.argv) >= 2 else "A.in"
G = open(infile).read().strip()
G = G.split("\n\n")
ans = 1
iter = 0
for grid in G:
    iter += 1
    grid = grid.split("\n")
    R = len(grid)
    C = len(grid[0])
    grids = []
    prev_c = 0
    for c in range(1, C):
        if all(grid[r][c] == "#" for r in range(R)):
            new_grid = []
            for rr in range(R):
                row = ""
                for cc in range(prev_c, c + 1):
                    row += grid[rr][cc]
                new_grid.append(row)
            prev_c = c
            grids.append(new_grid)

    starts = []
    ends = []
    for gr in grids:
        R = len(gr)
        C = len(gr[0])
        for r in range(R):
            for c in range(C):
                if gr[r][c] == "S":
                    ends.append((r, c))
                elif gr[r][c] == "@":
                    starts.append((r, c))
    max_dist = get_max(starts, ends, grids, iter)
    # print(max_dist)

    pq = []
    for i in range(len(GRID_MOVES)):
        heapq.heappush(pq, (max_dist, starts, i, 1))

    memo = {}
    while pq:
        h, pos, mv, d = heapq.heappop(pq)
        new_pos = []
        for i, grid in enumerate(grids):
            R = len(grid)
            C = len(grid[0])
            r, c = pos[i]

            # if grid[r][c] == "S":
            #     new_pos.append((r, c))
            #     continue
            dr, dc = GRID_MOVES[mv]
            rr, cc = r + dr, c + dc
            assert not (rr < 0 or cc < 0 or rr >= R or cc >= C)
            if grid[rr][cc] == "#":
                new_pos.append((r, c))
            else:
                new_pos.append((rr, cc))
        # print(pos)
        # print(new_pos, mv)

        assert len(new_pos) == len(pos)
        key = tuple(new_pos)
        if key in memo and memo[key] <= d:
            continue
        memo[key] = d

        if all(new_pos[i] == ends[i] for i in range(len(ends))):
            ans *= d
            break
        else:
            new_max = get_max(new_pos, ends, grids, iter) + d
            # print(new_max)
            for i in range(len(GRID_MOVES)):
                heapq.heappush(pq, (new_max, new_pos, i, d + 1))
    print(ans)

print(ans)
