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

# right, down, left, up
GRID_MOVES = [(0, 1), (1, 0), (0, -1), (-1, 0)]

move_to_point = {0: "-7J", 1: "|JL", 2: "-LF", 3: "|F7"}
costs = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
remove = {
    0: {"F", "L", "-"},
    1: {"|", "F", "7"},
    2: {"7", "J", "-"},
    3: {"|", "L", "J"},
}

infile = sys.argv[1] if len(sys.argv) >= 2 else "A.in"
G = open(infile).read().strip()
G = G.split("\n")
R = len(G)
C = len(G[0])
g = []
for r in range(R):
    gg = []
    for c in range(C):
        gg.append(G[r][c])
    g.append(gg)

ans = 0

TOTAL = sum(ch != "#" for row in g for ch in row)

poss = [[["|", "-", "7", "J", "L", "F"] for c in range(C)] for r in range(R)]


def check_isolated_loop(sr, sc, full=False):
    start = g[sr][sc]
    first = {
        "-": (0, 0),
        "|": (1, 1),
        "F": (0, 1),
        "7": (2, 1),
        "L": (0, 3),
        "J": (2, 3),
    }
    if start not in first:
        return False
    d0, need = first[start]
    dr = {0: (0, 1), 1: (-1, 0), 2: (0, -1), 3: (1, 0)}[d0]

    seen = set()
    q = deque()
    q.append((sr + dr[0], sc + dr[1], d0))
    while q:
        r, c, dir = q.popleft()
        if not (0 <= r < R and 0 <= c < C):
            return False
        if (r, c) == (sr, sc):
            size = len(seen) + 1
            if dir != need:
                return False
            return size == TOTAL if full else size < TOTAL
        if (r, c) in seen:
            return False
        seen.add((r, c))
        path = g[r][c]
        # 0 - right, 1 - up, 2 - left, 3 - down
        if dir == 0:
            if path not in "-7J":
                return False
            if path == "7":
                q.append((r + 1, c, 3))
            elif path == "-":
                q.append((r, c + 1, 0))
            else:
                q.append((r - 1, c, 1))
        elif dir == 1:
            if path not in "|F7":
                return False
            if path == "F":
                q.append((r, c + 1, 0))
            elif path == "7":
                q.append((r, c - 1, 2))
            else:
                q.append((r - 1, c, 1))
        elif dir == 2:
            if path not in "-LF":
                return False
            if path == "L":
                q.append((r - 1, c, 1))
            elif path == "F":
                q.append((r + 1, c, 3))
            else:
                q.append((r, c - 1, 2))
        elif dir == 3:
            if path not in "|LJ":
                return False
            if path == "L":
                q.append((r, c + 1, 0))
            elif path == "J":
                q.append((r, c - 1, 2))
            else:
                q.append((r + 1, c, 3))
    return False


def check_loop():
    for r in range(R):
        for c in range(C):
            if g[r][c] not in "#.":
                return check_isolated_loop(r, c, full=True)
    return True


CONN = {"-": (0, 2), "|": (1, 3), "F": (0, 1), "7": (1, 2), "L": (0, 3), "J": (2, 3)}


def check_adj(r, c, sym):
    for i, (dr, dc) in enumerate(GRID_MOVES):
        rr, cc = r + dr, c + dc
        connects = i in CONN[sym]
        if rr < 0 or rr >= R or cc < 0 or cc >= C:
            if connects:
                return False
            continue
        n = g[rr][cc]
        if connects:
            if not (n in move_to_point[i] or n == "."):
                return False
        else:
            if n in move_to_point[i]:
                return False
    return True


changed = True
while changed:
    changed = False
    for r in range(R):
        for c in range(C):
            if g[r][c] != ".":
                poss[r][c].clear()
                continue
            me = []
            cnt = []
            for i, (dr, dc) in enumerate(GRID_MOVES):
                rr = r + dr
                cc = c + dc
                if rr < 0 or rr >= R or cc < 0 or cc >= C:
                    cnt.append(i)
                    continue
                if g[rr][cc] in move_to_point[i]:
                    me.append(i)
                elif g[rr][cc] != ".":
                    cnt.append(i)

            for sym in cnt:
                poss[r][c] = [x for x in poss[r][c] if x not in remove[sym]]
            for sym in me:
                poss[r][c] = [x for x in poss[r][c] if x in remove[sym]]

            if len(poss[r][c]) == 1:
                changed = True
                g[r][c] = poss[r][c][0]
                continue

empty = 0
empty_pos = []
for r in range(R):
    for c in range(C):
        if g[r][c] == ".":
            empty += 1
            empty_pos.append((r, c))

pos_ind = {}


def get_next(r, c):
    if (r, c) not in pos_ind:
        pos_ind[(r, c)] = -1
    pos_ind[(r, c)] += 1
    return pos_ind[(r, c)]


finished = 0
while True:
    while finished < empty:
        nr, nc = empty_pos[finished]
        next = get_next(nr, nc)
        if next < len(poss[nr][nc]):
            sym = poss[nr][nc][next]
            g[nr][nc] = sym
            if check_adj(nr, nc, sym) and not check_isolated_loop(nr, nc):
                finished += 1
            continue
        finished -= 1
        g[nr][nc] = "."
        pos_ind[(nr, nc)] = -1
    if check_loop():
        break
    finished -= 1

for r in range(R):
    for c in range(C):
        if g[r][c] not in "#.":
            ans += (1 + r + 1000 * c) * costs[g[r][c]]
print(ans)
