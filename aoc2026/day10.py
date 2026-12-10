# Advent of Code 2026, Day 10
# https://adventofcode.com/2026/day/10
from collections import defaultdict
from heapq import heappop, heappush
from itertools import product

from utils import download_puzzle_input, run


def parse(data):
    return data.split("\n\n")


# Part One
def find(grid, needle):
    return {(x, y) for y, row in enumerate(grid) for x, c in enumerate(row) if c in needle}


def manhattan_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def get_neighbors(node):
    x, y = node
    return {(x + dx, y + dy) for dx, dy in {(1, 0), (0, 1), (-1, 0), (0, -1)}}


def reconstruct_path(came_from, p):
    path = [p]
    while p in came_from:
        p = came_from[p]
        path.append(p)
    return list(reversed(path))


def find_path(grid, start, goal):
    open_set = {start}
    closed_set = find(grid, "#@") - open_set
    came_from = dict()
    g = {start: 0}
    f = {start: manhattan_distance(start, goal)}

    while open_set:
        current = min(open_set, key=lambda x: f[x])
        if current == goal:
            return reconstruct_path(came_from, current)
        open_set.remove(current)
        closed_set.add(current)
        g_score = g[current] + 1
        for nb in get_neighbors(current):
            if nb in closed_set:
                continue
            if nb not in open_set:
                open_set.add(nb)
            elif g_score >= g[nb]:
                continue
            came_from[nb] = current
            g[nb] = g_score
            f[nb] = g_score + manhattan_distance(nb, goal)
    return []


def solve(data):
    grid = data.split("\n")
    starts = find(grid, "@")
    goals = find(grid, "S")
    paths = defaultdict(dict)
    for s, g in product(starts, goals):
        path = find_path(grid, s, g)
        if path:
            paths[s][g] = path
    assert all(len(v) == 1 for v in paths.values())
    return sum(len(list(v.values())[0]) - 1 for v in paths.values())


def part_1(data):
    total = 1
    for grid in parse(data):
        total *= solve(grid)
    return total


# Part Two
def get_neighbors2(node, grid):
    nbh = []
    for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        nb = ((x + dx, y + dy) if grid[y + dy][x + dx] != "#" else (x, y) for x, y in node)
        nbh.append(tuple(nb))
    return nbh


def manhattan_distance2(node, goal):
    return max(manhattan_distance(n, g) for n, g in zip(node, goal))


def find_path2(grid, start, goal):
    open_set = {start}
    closed_set = set()
    came_from = dict()
    g = {start: 0}
    f = {start: manhattan_distance2(start, goal)}
    heap = [(f[start], start)]

    while open_set:
        _, current = heappop(heap)
        if current not in open_set:
            continue
        if current == goal:
            return reconstruct_path(came_from, current)
        open_set.remove(current)
        closed_set.add(current)
        g_score = g[current] + 1
        for nb in get_neighbors2(current, grid):
            if nb in closed_set:
                continue
            if nb not in open_set:
                open_set.add(nb)
            elif g_score >= g[nb]:
                continue
            came_from[nb] = current
            g[nb] = g_score
            f[nb] = g_score + manhattan_distance2(nb, goal)
            heappush(heap, (f[nb], nb))
    return []


def solve2(data):
    grid = data.split("\n")
    starts = tuple(sorted(find(grid, "@")))
    goals = tuple(sorted(find(grid, "S")))
    return len(find_path2(grid, starts, goals)) - 1


def part_2(data):
    total = 1
    for grid in parse(data):
        total *= solve2(grid)
    return total


if __name__ == "__main__":
    download_puzzle_input()
    run(solve, "data/day10-example.txt", expected=[28, 36, 48])
    run(part_1, "data/day10-example.txt", expected=28 * 36 * 48)
    run(part_1, "data/day10-data.txt", expected=32286965760)
    run(solve2, "data/day10-example.txt", expected=[21, 16, 34])
    run(part_2, "data/day10-example.txt", expected=21 * 16 * 34)
    run(part_2, "data/day10-data.txt", expected=669222000)
