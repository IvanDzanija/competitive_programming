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
    sc = G[0]
    o = "roygbv"
    ind = 0
    ans = 0
    for c in sc:
        curr = 0
        ind += 1
        curr += 1
        ind %= len(o)
        while o[ind] != c:
            ind += 1
            curr += 1
            ind %= len(o)
        ans += curr
    print(ans)

    return 0


if __name__ == "__main__":
    main()
