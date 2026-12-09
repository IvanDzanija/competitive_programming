from functools import cache, cached_property
from collections import deque, Counter, OrderedDict
from itertools import *
from math import *
import sys
import heapq
from bisect import bisect_left, bisect_right
from copy import deepcopy
from dataclasses import dataclass
import re
from builtins import pow

GRID_MOVES = [(0, 1), (1, 0), (0, -1), (-1, 0)]

infile = sys.argv[1] if len(sys.argv) >= 2 else "A.in"
G = open(infile).read().strip()
G = G.split("\n")

seed = G[0].split(": ")[1]
oseed = seed
start = int(G[1].split(": ")[1])
start += 100000000000000
size = int(G[2].split(": ")[1])
a = []
i = 0
tot = len(seed)

while tot < start:
    tot += i
    i += 1
    a.append(tot)


def dfs(pos):
    if pos <= a[0]:
        return seed[pos - 1]
    ind = bisect_left(a, pos)
    take = ind
    ind -= 1
    dist = pos - a[ind]
    npos = take + (take - dist)
    return dfs(npos)


for i in range(start, start + size):
    print(dfs(i), end="")
print()
