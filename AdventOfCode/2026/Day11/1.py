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

    scope = {"acc": 499}
    for row in G:
        print(row)
        row = row.split(" if ")
        print(row)
        if len(row) == 1:
            exec(row[0], scope)
        else:
            command = "if " + row[1] + ":\n\t" + row[0]
            exec(command, scope)
        print(scope["acc"])
    print(scope["acc"])


if __name__ == "__main__":
    main()
