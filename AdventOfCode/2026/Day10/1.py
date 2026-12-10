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
    G = G.split("\n\n")
    ans = 1
    for grid in G:
        grid = grid.split("\n")
        R = len(grid)
        C = len(grid[0])
        starts = []
        ends = []
        for r in range(R):
            for c in range(C):
                if grid[r][c] == "S":
                    ends.append((r, c))
                elif grid[r][c] == "@":
                    starts.append((r, c))

        q = deque()
        for i, (r, c) in enumerate(starts):
            q.append((r, c, i, 0))
        res = 0
        finished = []
        seen = set()
        while q:
            r, c, i, d = q.popleft()
            if i in finished or (r, c, i) in seen or grid[r][c] == "#":
                continue
            seen.add((r, c, i))
            if (r, c) in ends:
                res += d
                finished.append(i)
                continue
            for dr, dc in GRID_MOVES:
                rr = r + dr
                cc = c + dc
                if r < 0 or r >= R or c < 0 or c >= C:
                    continue
                q.append((rr, cc, i, d + 1))
        ans *= res
    print(ans)


if __name__ == "__main__":
    main()
