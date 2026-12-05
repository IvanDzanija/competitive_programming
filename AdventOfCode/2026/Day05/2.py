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

sys.setrecursionlimit(100000)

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


ans = set()
memo = set()


def choose(G, ind, val):
    if ind >= len(G) or (val, ind) in memo:
        return
    memo.add((val, ind))
    for i in range(len(G)):
        choose(G, i, val)
    ans.add(val)
    x = G[ind][1 : len(G[ind]) - 1]
    a = conv(val, x)
    if a > 9999:
        return
    for i in range(len(G)):
        choose(G, i, a)


def main():
    infile = sys.argv[1] if len(sys.argv) >= 2 else "A.in"
    G = open(infile).read().strip()
    G = G.split(" ")
    choose(G, 0, 0)
    print(sum(ans))


if __name__ == "__main__":
    main()
