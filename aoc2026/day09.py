# Advent of Code 2026, Day 9
# https://adventofcode.com/2026/day/09
from copy import deepcopy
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
            raise RuntimeError(f"{self.p}: {self.sides}")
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
    def sides(self):
        return self.t, self.r, self.b, self.l

    @property
    def char(self):
        self.update()
        if self.sides == (False, False, False, False):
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

    @property
    def rank(self):
        sides = self.sides
        n_n = sum(s is None for s in sides)
        n_t = sum(s is True for s in sides)
        n_f = sum(s is False for s in sides)
        if n_f == 4:
            return 0
        if n_t == 2 or n_f == 2:
            return 1
        return n_n

    def options(self):
        for char in "|-F7LJ":
            n = Node(self.x, self.y, char)
            if all(s is None or s == o for s, o in zip(self.sides, n.sides)):
                yield n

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


def part_1(data):
    grid = parse(data)
    set_borders(grid)
    connect_neighbors(grid)
    return sum(price(n.p, n.char) for n in chain(*grid))


# Part Two
def print_rank(rank, grid):
    print()
    w, h = len(grid[0]), len(grid)
    for y in range(h):
        for x in range(w):
            print(str(rank.get((x, y), ".")), end="")
        print()


def cc4(rank):
    open_set = set(p for p, r in rank.items() if r > 0)
    groups = []
    while open_set:
        start = open_set.pop()
        todo = {start}
        group = {start: rank[start]}
        while todo:
            x, y = todo.pop()
            for x1, y1 in ((x, y - 1), (x + 1, y), (x, y + 1), (x - 1, y)):
                if (x1, y1) not in open_set:
                    continue
                open_set.remove((x1, y1))
                group[(x1, y1)] = rank[(x1, y1)]
                todo.add((x1, y1))
        groups.append(group)
    return groups


def find_gaps(grid):
    rank = {(x, y): n.rank for y, row in enumerate(grid) for x, n in enumerate(row)}
    rank = {p: r for p, r in rank.items() if r > 1}
    gaps = cc4(rank)
    return gaps


def fill_gap(grid, gap):
    if not gap:
        yield grid
        return
    idx = gap.keys()
    (x, y), _r = min(gap.items(), key=lambda x: x[1])
    for n in grid[y][x].options():
        grid1 = deepcopy(grid)
        grid1[n.y][n.x] = n
        try:
            connect_neighbors(grid1)
        except RuntimeError:
            continue
        gap1 = {(x, y): grid1[y][x].rank for x, y in idx}
        if any(r == 0 for r in gap1.values()):
            continue
        else:
            yield from fill_gap(grid1, {(x, y): r for (x, y), r in gap1.items() if r > 1})


def fill_options(grid, gap):
    # Solve on a small copy around the gap; yield the sides of the gap's nodes
    x0, y0 = min(x for x, _ in gap), min(y for _, y in gap)
    x1, y1 = max(x for x, _ in gap), max(y for _, y in gap)
    sub = deepcopy([row[x0 : x1 + 1] for row in grid[y0 : y1 + 1]])
    for n in chain(*sub):
        n.p -= complex(x0, y0)
    for sub1 in fill_gap(sub, {(x - x0, y - y0): r for (x, y), r in gap.items()}):
        yield {(x, y): sub1[y - y0][x - x0].sides for x, y in gap}


def paste(grid, fill):
    for (x, y), sides in fill.items():
        n = grid[y][x]
        n.t, n.r, n.b, n.l = sides


def n_loops(grid):
    seen = set()
    count = 0
    for n in chain(*grid):
        todo = [(n.x, n.y)] if any(n.sides) else []
        count += bool(todo) and (n.x, n.y) not in seen
        while todo:
            x, y = todo.pop()
            if (x, y) not in seen:
                seen.add((x, y))
                t, r, b, l = grid[y][x].sides
                todo += [p for p, s in (((x, y - 1), t), ((x + 1, y), r), ((x, y + 1), b), ((x - 1, y), l)) if s]
    return count


def part_2(data):
    grid = parse(data)
    set_borders(grid)
    connect_neighbors(grid)
    gaps = find_gaps(grid)
    print_grid(grid)
    fills = [list(fill_options(grid, gap)) for gap in gaps]
    for options in fills:
        paste(grid, options[0])
    while n_loops(grid) > 1:
        for options in fills:
            paste(grid, min(options, key=lambda fill: paste(grid, fill) or n_loops(grid)))
    print_grid(grid)
    return sum(price(n.p, n.char) for n in chain(*grid))


if __name__ == "__main__":
    download_puzzle_input()
    run(part_1, "data/day09-example.txt", expected=[290521, 50104, 1853455])
    run(part_1, "data/day09-data.txt", expected=8058812105)
    run(part_2, "data/day09-example.txt", expected=[662985, 50104, 2663193])
    run(part_2, "data/day09-data.txt", expected=8748481587)
