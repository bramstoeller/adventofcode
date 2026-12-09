# Advent of Code 2026, Day 9
# https://adventofcode.com/2026/day/09
from itertools import chain

from utils import download_puzzle_input, run

"""
# is an obstruction; no traces can pass through this tile.
. is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
| is a vertical trace. It connects to the tiles above and below it.
- is a horizontal trace. It connects to its left and right.
The last four types of tiles are all corner-shaped traces:
    F connects to the tile below it and the tile to the right.
    7 connects to the tile below it and the tile to the left.
    L connects to the tile above it and the tile to the right.
    J connects to the tile above it and the tile to the left.
"""

TIMES = {"#": 0, ".": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


class Node:
    p: complex
    t: bool | None = None
    r: bool | None = None
    b: bool | None = None
    l: bool | None = None

    def __init__(self, x, y, char):
        self.p = complex(x, y)
        if char == ".":
            return
        connected = {"#": "", "|": "tb", "-": "rl", "F": "rb", "7": "bl", "L": "tr", "J": "tl"}[char]
        self.t, self.r, self.b, self.l = (side in connected for side in "trbl")

    def update(self):
        n_t = sum([self.t is True, self.r is True, self.b is True, self.l is True])
        n_f = sum([self.t is False, self.r is False, self.b is False, self.l is False])
        if n_f == 4:  # obstruction
            return
        if n_t > 2 or n_f > 2:
            raise RuntimeError(f"{self.p}: ({self.t},{self.r},{self.b},{self.l})")
        if n_t == 2:
            self.t = bool(self.t)
            self.r = bool(self.r)
            self.b = bool(self.b)
            self.l = bool(self.l)
        if n_f == 2:
            self.t = self.t is not False
            self.r = self.r is not False
            self.b = self.b is not False
            self.l = self.l is not False

    @property
    def char(self):
        self.update()
        if (self.t, self.r, self.b, self.l) == (False, False, False, False):
            return "#"
        if self.t and self.b:
            return "|"
        if self.l and self.r:
            return "-"
        if self.r and self.b:
            return "F"
        if self.b and self.l:
            return "7"
        if self.t and self.r:
            return "L"
        if self.t and self.l:
            return "J"
        return "."

    @property
    def x(self):
        return int(self.p.real)

    @property
    def y(self):
        return int(self.p.imag)

    def __repr__(self):
        return f"{self.p}: {self.char} ({self.t},{self.r},{self.b},{self.l})"


def parse(data):
    return [[Node(x, y, c) for x, c in enumerate(row)] for y, row in enumerate(data.split("\n"))]


# Part One
def print_grid(grid):
    print()
    for row in grid:
        print("".join(n.char for n in row))


def price(p, c):
    return int(1000 * p.real + p.imag + 1) * TIMES[c]


def set_borders(grid):
    for n in grid[0]:
        n.t = False
    for n in grid[-1]:
        n.b = False
    for r in grid:
        r[0].l = r[-1].r = False
    return grid


def connect_neighbors(grid):
    w, h = len(grid[0]), len(grid)
    total = 0
    while total != sum(price(n.p, n.char) for n in chain(*grid)):
        total = sum(price(n.p, n.char) for n in chain(*grid))
        for y, row in enumerate(grid):
            for x, n in enumerate(row):
                if n.t is not None and y > 0:
                    grid[y - 1][x].b = n.t
                if n.r is not None and x < w - 1:
                    grid[y][x + 1].l = n.r
                if n.b is not None and y < h - 1:
                    grid[y + 1][x].t = n.b
                if n.l is not None and x > 0:
                    grid[y][x - 1].r = n.l
                n.update()
    return grid


def part_1(data):
    grid = parse(data)
    grid = set_borders(grid)
    grid = connect_neighbors(grid)
    return sum(price(n.p, n.char) for n in chain(*grid))


# Part Two
def find_routes(grid):
    return grid


def part_2(data):
    grid = parse(data)
    grid = set_borders(grid)
    grid = connect_neighbors(grid)
    print_grid(grid)
    return sum(price(n.p, n.char) for n in chain(*grid))


if __name__ == "__main__":
    download_puzzle_input()
    run(part_1, "data/day09-example.txt", expected=[290521, 50104, 1853455])
    run(part_1, "data/day09-data.txt", expected=8058812105)
    run(part_2, "data/day09-example.txt", expected=[662985, 50104, 2663193])
    run(part_2, "data/day09-data.txt")
