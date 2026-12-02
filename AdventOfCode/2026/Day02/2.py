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
    nind = 1
    ind = 0
    ans = 0
    seen = [0] * len(sc)
    for _ in sc:
        mx = 0
        bind = -1
        for i, r in enumerate(sc):
            if seen[i]:
                continue
            curr = 0
            ind = nind
            while o[ind] != r:
                ind += 1
                curr += 1
                ind %= len(o)

            ind += 1
            curr += 1
            ind %= len(o)
            if curr > mx:
                mx = max(mx, curr)
                bind = i

        nind += mx
        nind %= len(o)
        ans += mx
        seen[bind] = 1

    print(ans)

    return 0


if __name__ == "__main__":
    main()
