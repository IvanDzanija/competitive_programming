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

g = {}
t = {}
b = {}


def dfs(node):
    if node in g:
        return g[node]
    elif node in t:
        anc, dx, dy = t[node]
        x, y = dfs(anc)
        return (x + dx, y + dy)
    else:
        anc1, anc2 = b[node]
        x1, y1 = dfs(anc1)
        x2, y2 = dfs(anc2)
        return ((x1 + x2) // 2, (y1 + y2) // 2)


def main():
    infile = sys.argv[1] if len(sys.argv) >= 2 else "A.in"
    G = open(infile).read().strip()
    G = G.split("\n")

    for r in G:
        r = r.split(" is ")
        if r[1].startswith("at"):
            coords = r[1].split(" ")[1].split(",")
            print(coords)
            g[r[0]] = (int(coords[0]), int(coords[1]))
        elif r[1].startswith("between"):
            r[1] = r[1].split("between ")[1]
            ancs = r[1].split(" and ")
            b[r[0]] = (ancs[0], ancs[1])
        else:
            coords = r[1].split(" from ")[0].split(",")
            anc = r[1].split(" from ")[1]
            t[r[0]] = (anc, int(coords[0]), int(coords[1]))
    print(dfs("SHOVEL"))

    return 0


if __name__ == "__main__":
    main()
