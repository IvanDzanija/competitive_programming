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
    ans = 0
    for seq in G:
        finished = False
        for i in range(1, len(seq) + 1):
            curr = {}
            for j, c in enumerate(seq):
                curr.setdefault(j % i, set()).add(c)
            print(curr)
            finished = True
            for val in curr.values():
                if len(val) > 2 or len(val) == 2 and "?" not in val:
                    finished = False
                    break

            if finished:
                ans += len(curr)
                print(len(curr))
                break

    print(ans)
    return 0


if __name__ == "__main__":
    main()
