from collections import defaultdict
from dataclasses import dataclass

import numpy as np


@dataclass
class Point:
    x: int
    y: int

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Point(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):
        return self * scalar

    def __truediv__(self, scalar):
        return Point(int(self.x / scalar), int(self.y / scalar))

    def __repr__(self):
        return f"{self.x},{self.y}"


def parse(raw_data: str) -> defaultdict:
    lines = raw_data.splitlines()
    g = {}
    for l in lines:
        parts = l.replace("+", "").replace(",", " ").split(" ")
        if parts[2] == "at":
            g[parts[0]] = ("AT", [Point(int(parts[3]), int(parts[4]))])
        elif parts[4] == "from":
            g[parts[0]] = ("FROM", [Point(int(parts[2]), int(parts[3])), parts[-1]])
        elif parts[2] == "between":
            g[parts[0]] = ("BETWEEN", [parts[3], parts[5]])
    return g


def parse2(raw_data: str) -> tuple[list, list, list]:
    nodes, eqs_x, eqs_y = set(), [], []
    lines = raw_data.splitlines()
    for l in lines:
        parts = l.replace("+", "").replace(",", " ").split(" ")
        node = parts[0]
        nodes.add(node)
        if parts[2] == "at":
            eqs_x.append(([node], [1], int(parts[3])))
            eqs_y.append(([node], [1], int(parts[4])))
        elif parts[4] == "from":
            nodes.add(parts[-1])
            eqs_x.append(([node, parts[-1]], [1, -1], int(parts[2])))
            eqs_y.append(([node, parts[-1]], [1, -1], int(parts[3])))
        elif parts[2] == "between":
            nodes.add(parts[3])
            nodes.add(parts[5])
            eqs_x.append(([node, parts[3], parts[5]], [2, -1, -1], 0))
            eqs_y.append(([node, parts[3], parts[5]], [2, -1, -1], 0))
    return sorted(nodes), eqs_x, eqs_y


# "AT", [Point(x,y)]
# "FROM", [Point(x,y), node: str]
# "BETWEEN", [node1: str, node2: str]


def get(g, node) -> Point:
    key, args = g[node]
    if key == "AT":
        return args[0]
    if key == "FROM":
        return args[0] + get(g, args[1])
    if key == "BETWEEN":
        return (get(g, args[0]) + get(g, args[1])) / 2


def part1(g: defaultdict):
    return get(g, "SHOVEL")


def part2(data: tuple[list, list]):
    nodes, eqs_x, eqs_y = data
    n = len(nodes)
    idx = {v: i for i, v in enumerate(nodes)}
    M = np.zeros((len(eqs_x), n))
    S = np.zeros((len(eqs_x), 2))
    for r, ((eq_nodes, eq_coefs, cx), (_, _, cy)) in enumerate(zip(eqs_x, eqs_y)):
        for eq_node, eq_coef in zip(eq_nodes, eq_coefs):
            M[r, idx[eq_node]] += eq_coef
        S[r] = cx, cy
    ind = idx["X"]
    sol, _, _, _ = np.linalg.lstsq(M, S, rcond=None)
    return f"{round(sol[ind, 0])},{round(sol[ind, 1])}"
