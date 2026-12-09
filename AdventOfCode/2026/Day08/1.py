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
    seed = G[0].split(": ")[1]
    start = int(G[1].split(": ")[1])
    size = int(G[2].split(": ")[1])
    cnt = len(seed)
    for i in range(1, 100):
        s = ""
        for j in range(i):
            s += seed[j + i - 1]
        seed += s[::-1]
    print(seed[start - 1 : start + size - 1])


if __name__ == "__main__":
    main()
