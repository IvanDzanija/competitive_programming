from functools import cache, cached_property
from collections import deque, Counter, OrderedDict
from itertools import *
from math import *
import sys
import heapq
import numpy as np
from copy import deepcopy
from dataclasses import dataclass
import re
from builtins import pow

GRID_MOVES = [(0, 1), (1, 0), (0, -1), (-1, 0)]

g = {}
t = {}
b = {}

vars = {}


def vari(name):
    if name not in vars:
        vars[name] = len(vars)
    return vars[name]


def main():
    infile = sys.argv[1] if len(sys.argv) >= 2 else "A.in"
    G = open(infile).read().strip()
    G = G.split("\n")

    for r in G:
        r = r.split(" is ")
        cc = vari(r[0])
        if r[1].startswith("at"):
            coords = r[1].split(" ")[1].split(",")
            g[cc] = (int(coords[0]), int(coords[1]))
        elif r[1].startswith("between"):
            r[1] = r[1].split("between ")[1]
            ancs = r[1].split(" and ")
            cvar1 = vari(ancs[0])
            cvar2 = vari(ancs[1])
            if cc in b:
                b[cc].append((cvar1, cvar2))
            else:
                b[cc] = []
                b[cc].append((cvar1, cvar2))

        else:
            coords = r[1].split(" from ")[0].split(",")
            anc = r[1].split(" from ")[1]
            cvar = vari(anc)
            if cc in t:
                t[cc].append((cvar, int(coords[0]), int(coords[1])))
            else:
                t[cc] = []
                t[cc].append((cvar, int(coords[0]), int(coords[1])))

    xs = []
    ys = []
    ax = []
    ay = []
    for k, coors in g.items():
        currx = []
        curry = []
        ax.append(coors[0])
        ay.append(coors[1])
        for var in range(len(vars)):
            if var != k:
                currx.append(0)
                curry.append(0)
            else:
                currx.append(1)
                curry.append(1)
        xs.append(currx)
        ys.append(curry)

    for k, val in b.items():
        for [anc1, anc2] in val:
            currx = []
            curry = []
            ax.append(0)
            ay.append(0)
            for var in range(len(vars)):
                if var != k and var != anc1 and var != anc2:
                    currx.append(0)
                    curry.append(0)
                elif var == k:
                    currx.append(2)
                    curry.append(2)
                else:
                    currx.append(-1)
                    curry.append(-1)

            xs.append(currx)
            ys.append(curry)

    for k, val in t.items():
        for [anc, x, y] in val:
            currx = []
            curry = []
            ax.append(-x)
            ay.append(-y)
            for var in range(len(vars)):
                if var != k and var != anc:
                    currx.append(0)
                    curry.append(0)
                elif var == k:
                    currx.append(-1)
                    curry.append(-1)
                else:
                    currx.append(1)
                    curry.append(1)
            xs.append(currx)
            ys.append(curry)

    A = np.array(xs, dtype=float)
    sx = np.linalg.lstsq(A, np.array(ax, dtype=float), rcond=None)[0]
    sy = np.linalg.lstsq(A, np.array(ay, dtype=float), rcond=None)[0]
    i = vars["X"]
    print(f"{int(sx[i])},{int(sy[i])}")


if __name__ == "__main__":
    main()
