# Advent of Code 2026, Day 10
# https://adventofcode.com/2026/day/10
from collections import deque
from heapq import heappop, heappush
from math import prod

from utils import download_puzzle_input, run


def parse(data):
    return data.split("\n\n")


# Part One
def find(grid, needle):
    return {(x, y) for y, row in enumerate(grid) for x, c in enumerate(row) if c == needle}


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


def solve(data):
    grid = data.split("\n")
    starts = tuple(sorted(find(grid, "@")))
    goals = tuple(sorted(find(grid, "S")))
    walls = find(grid, "#")
    return sum(all_distances(g, walls)[s] for s, g in zip(starts, goals))


def part_1(data):
    return prod(solve(grid) for grid in parse(data))


# Part Two
def get_neighbors(node, walls):
    nbh = []
    for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        nb = ((x + dx, y + dy) if (x + dx, y + dy) not in walls else (x, y) for x, y in node)
        nbh.append(tuple(nb))
    return nbh


def find_path(walls, start, goal, dist_fn):
    g = {start: 0}
    heap = [(dist_fn(start), 0, start)]
    while heap:
        _f, neg_g, current = heappop(heap)
        if current == goal:
            return g[current]
        if -neg_g > g[current]:
            continue
        g_score = g[current] + 1
        for nb in get_neighbors(current, walls):
            if nb in g and g_score >= g[nb]:
                continue
            g[nb] = g_score
            f = g_score + dist_fn(nb)
            heappush(heap, (f, -g_score, nb))
    return None


def solve2(data):
    grid = data.split("\n")
    starts = tuple(sorted(find(grid, "@")))
    goals = tuple(sorted(find(grid, "S")))
    walls = find(grid, "#")
    distances = tuple(all_distances(goal, walls) for goal in goals)

    def dist(nb):
        return max(d[n] for n, d in zip(nb, distances))

    return find_path(walls, starts, goals, dist)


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
