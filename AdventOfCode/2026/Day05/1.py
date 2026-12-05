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


def conv(val, s):
    if s == "oct":
        return int(oct(val)[2:])
    elif "*" in s:
        return val * int(s[1 : len(s)])
    elif "/" in s:
        return val // int(s[1 : len(s)])
    elif "->" in s:
        a = s.split("->")[0]
        b = s.split("->")[1]
        val = str(val)
        val = val.replace(a, b)
        return int(val)
    elif s == "bksp":
        return val // 10
    else:
        return val * 10 + int(s)


def main():
    infile = sys.argv[1] if len(sys.argv) >= 2 else "A.in"
    G = open(infile).read().strip()
    G = G.split(" ")
    ans = set()
    for x in G:
        x = x[1 : len(x) - 1]
        a = conv(0, x)
        ans.add(a)
        for y in G:
            y = y[1 : len(y) - 1]
            b = conv(a, y)
            ans.add(b)
            for z in G:
                z = z[1 : len(z) - 1]
                c = conv(b, z)
                ans.add(c)
    print(sum(ans))


if __name__ == "__main__":
    main()
