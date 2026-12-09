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


def main():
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
    changed = True
    while changed:
        changed = False
        for r in range(R):
            for c in range(C):
                if g[r][c] != ".":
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
                if len(me) == 2:
                    changed = True
                    if 0 in me and 1 in me:
                        g[r][c] = "F"
                    elif 0 in me and 2 in me:
                        g[r][c] = "-"
                    elif 0 in me and 3 in me:
                        g[r][c] = "L"
                    elif 1 in me and 2 in me:
                        g[r][c] = "7"
                    elif 1 in me and 3 in me:
                        g[r][c] = "|"
                    elif 2 in me and 3 in me:
                        g[r][c] = "J"
                if len(cnt) == 2:
                    changed = True
                    if 0 in cnt and 1 in cnt:
                        g[r][c] = "J"
                    elif 0 in cnt and 2 in cnt:
                        g[r][c] = "|"
                    elif 0 in cnt and 3 in cnt:
                        g[r][c] = "7"
                    elif 1 in cnt and 2 in cnt:
                        g[r][c] = "L"
                    elif 1 in cnt and 3 in cnt:
                        g[r][c] = "-"
                    elif 2 in cnt and 3 in cnt:
                        g[r][c] = "F"

    for r in range(R):
        print(g[r])
        for c in range(C):
            if g[r][c] not in "#.":
                ans += (1 + r + 1000 * c) * costs[g[r][c]]
    print(ans)


if __name__ == "__main__":
    main()
