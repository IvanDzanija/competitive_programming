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
INF = 10**30


def transform(row):
    _, rhs = row.split(" = ")
    if rhs.endswith("- acc"):
        num = rhs.split(" - ")[0]
        first = int(num)
        op = "-"
        second = "a"
        return first, op, second
    else:
        rhs = rhs.replace("acc", "")
        first = "a"
        if " + " in rhs:
            num = rhs.replace(" + ", "")
            op = "-"
            second = int(num)
        else:
            num = rhs.replace(" - ", "")
            op = "+"
            second = int(num)
        return first, op, second


# 0 - < , 1 - >
def parse(rows):
    ret = []
    for row in rows:
        row = row.split(" if ")
        if len(row) == 1:
            ret.append((0, transform(row[0]), -1, -1))
        else:
            if (" < ") in row[1]:
                num = row[1].replace("acc < ", "")
                ret.append((1, transform(row[0]), 0, int(num)))
            else:
                num = row[1].replace("acc > ", "")
                ret.append((1, transform(row[0]), 1, int(num)))
    return ret


def clip(ranges, lo, hi):
    ret = []
    for a, b in ranges:
        a, b = (max(a, lo), min(b, hi))
        if a <= b:
            ret.append((a, b))
    return ret


def merge(ranges):
    ranges.sort()
    ret = []
    for a, b in ranges:
        if ret and a <= ret[-1][1] + 1:
            ret[-1] = (ret[-1][0], max(ret[-1][1], b))
        else:
            ret.append((a, b))
    return ret


def step(ins, ranges):
    kind, eq, op, num = ins
    if eq[1] == "-":
        if eq[0] == "a":
            new_ranges = [(a - eq[2], b - eq[2]) for a, b in ranges]
        else:
            new_ranges = [(eq[0] - b, eq[0] - a) for a, b in ranges]
    else:
        new_ranges = [(eq[2] + a, eq[2] + b) for a, b in ranges]
    if kind == 0:
        return merge(new_ranges)
    else:
        if op == 0:
            tlo, thi = -INF, num - 1
            flo, fhi = num, INF
        else:
            tlo, thi = num + 1, inf
            flo, fhi = -INF, num
        new_ranges = clip(new_ranges, tlo, thi) + clip(ranges, flo, fhi)
        return merge(new_ranges)


infile = sys.argv[1] if len(sys.argv) >= 2 else "A.in"
G = open(infile).read().strip()
G = G.split("\n")

G = G[::-1]
ins = parse(G)
ranges = [(2026, 2026)]
for i in ins:
    ranges = step(i, ranges)
    # print(ranges)
# print(ranges)
print(sum((b - a + 1) for a, b in ranges))
