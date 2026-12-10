# Advent of Code 2026, Day 10
# https://adventofcode.com/2026/day/10
from heapq import heappop, heappush
from itertools import product
from math import prod

from utils import download_puzzle_input, run


def parse(data):
    return data.split("\n\n")


# Part One
def find(grid, needle):
    return {(x, y) for y, row in enumerate(grid) for x, c in enumerate(row) if c in needle}


def manhattan_distance(node, goal):
    return max(abs(x2 - x1) + abs(y2 - y1) for (x1, y1), (x2, y2) in zip(node, goal))


def get_neighbors(node, walls):
    nbh = []
    for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        nb = ((x + dx, y + dy) if (x + dx, y + dy) not in walls else (x, y) for x, y in node)
        nbh.append(tuple(nb))
    return nbh


def find_path(walls, start, goal):
    open_set = {start}
    closed_set = set()
    g = {start: 0}
    f = {start: manhattan_distance(start, goal)}
    heap = [(f[start], start)]

    while open_set:
        _, current = heappop(heap)
        if current not in open_set:
            continue
        if current == goal:
            return g[current]
        open_set.remove(current)
        closed_set.add(current)
        g_score = g[current] + 1
        for nb in get_neighbors(current, walls):
            if nb in closed_set:
                continue
            if nb not in open_set:
                open_set.add(nb)
            elif g_score >= g[nb]:
                continue
            g[nb] = g_score
            f[nb] = g_score + manhattan_distance(nb, goal)
            heappush(heap, (f[nb], nb))
    return None


def solve(data):
    grid = data.split("\n")
    starts = find(grid, "@")
    goals = find(grid, "S")
    walls = find(grid, "#")
    paths = {}
    for s, g in product(starts, goals):
        path_len = find_path(walls - {s}, (s,), (g,))
        if path_len is not None:
            assert s not in paths
            paths[s] = path_len
    return sum(paths.values())


def part_1(data):
    return prod(solve(grid) for grid in parse(data))


# Part Two
def solve2(data):
    grid = data.split("\n")
    starts = tuple(sorted(find(grid, "@")))
    goals = tuple(sorted(find(grid, "S")))
    return find_path(find(grid, "#"), starts, goals)


def part_2(data):
    return prod(solve2(grid) for grid in parse(data))


if __name__ == "__main__":
    download_puzzle_input()
    run(solve, "data/day10-example.txt", expected=[28, 36, 48])
    run(part_1, "data/day10-example.txt", expected=28 * 36 * 48)
    run(part_1, "data/day10-data.txt", expected=32286965760)
    run(solve2, "data/day10-example.txt", expected=[21, 16, 34])
    run(part_2, "data/day10-example.txt", expected=21 * 16 * 34)
    run(part_2, "data/day10-data.txt", expected=669222000)
