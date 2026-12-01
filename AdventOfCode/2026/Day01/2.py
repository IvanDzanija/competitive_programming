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
    nums = [int(x) for x in G]
    cnt = Counter(nums).most_common()[:-4:-1]
    ans = 1
    for x in cnt:
        ans *= x[0]

    print(ans)


if __name__ == "__main__":
    main()
