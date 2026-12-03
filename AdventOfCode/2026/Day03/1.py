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
    R = len(G)
    C = len(G[0])
    visited = set()
    for r in range(R):
        for c in range(C):
            if G[r][c] == "#":
                visited.add((r, c))
    ans = 0
    for f in visited:
        for s in visited:
            if abs(f[0] - s[0]) != abs(f[1] - s[1]):
                continue
            if f[0] == s[0] or f[1] == s[1]:
                continue
            ff = (f[0], s[1])
            ss = (s[0], f[1])
            if ff in visited and ss in visited:
                ans += 1
    print(ans // 4)
    return 0


if __name__ == "__main__":
    main()
