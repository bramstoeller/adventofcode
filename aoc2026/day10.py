# Advent of Code 2026, Day 10
# https://adventofcode.com/2026/day/10
from collections import deque
from heapq import heappop, heappush
from itertools import product
from math import prod

from utils import download_puzzle_input, run


def parse(data):
    return data.split("\n\n")


# Part One
def find(grid, needle):
    return {(x, y) for y, row in enumerate(grid) for x, c in enumerate(row) if c in needle}


def max_manhattan_distance(node, goal):
    return max(abs(x2 - x1) + abs(y2 - y1) for (x1, y1), (x2, y2) in zip(node, goal))


def get_neighbors(node, walls):
    nbh = []
    for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        nb = ((x + dx, y + dy) if (x + dx, y + dy) not in walls else (x, y) for x, y in node)
        nbh.append(tuple(nb))
    return nbh


def find_path(walls, start, goal, dist_fn):
    g = {start: 0}
    heap = [(max_manhattan_distance(start, goal), 0, start)]
    while heap:
        _f, g_current, current = heappop(heap)
        if current == goal:
            return g[current]
        if g_current > g[current]:
            continue
        g_score = g[current] + 1
        for nb in get_neighbors(current, walls):
            if nb in g and g_score >= g[nb]:
                continue
            g[nb] = g_score
            f = g_score + dist_fn(nb, goal)
            heappush(heap, (f, g_score, nb))
    return None


def solve(data):
    grid = data.split("\n")
    starts = find(grid, "@")
    goals = find(grid, "S")
    walls = find(grid, "#")
    paths = {}
    for s, g in product(starts, goals):
        path_len = find_path(walls - {s}, (s,), (g,), max_manhattan_distance)
        if path_len is not None:
            assert s not in paths
            paths[s] = path_len
    return sum(paths.values())


def part_1(data):
    return prod(solve(grid) for grid in parse(data))


# Part Two
def all_distances(goal, walls):
    g = {goal: 0}
    queue = deque([goal])
    while queue:
        x, y = queue.popleft()
        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            nb = (x + dx, y + dy)
            if nb in walls or nb in g:
                continue
            g[nb] = g[(x, y)] + 1
            queue.append(nb)
    return g


def solve2(data):
    grid = data.split("\n")
    starts = tuple(sorted(find(grid, "@")))
    goals = tuple(sorted(find(grid, "S")))
    walls = find(grid, "#")
    distances = tuple(all_distances(goal, walls) for goal in goals)
    return find_path(walls, starts, goals, lambda nb, _: max(d[n] for n, d in zip(nb, distances)))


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
