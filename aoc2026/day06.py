# Advent of Code 2026, Day 6
# https://adventofcode.com/2026/day/06

from collections import defaultdict


def parse(data):
    graph = defaultdict(set)
    for line in data.split("\n"):
        a, b = line.split("-")
        for n in map(int, b.split(",")):
            graph[n].add(int(a))
            graph[int(a)].add(n)
    return graph


# Part One
def fill_grid(graph):
    # First corner
    corner = next(node for node, nbh in graph.items() if len(nbh) == 2)

    # First row
    row = [corner]
    while True:
        row.append(next(node for node in graph[row[-1]] if len(graph[node]) < 4 and node not in row))  # Border tiles
        if len(graph[row[-1]]) == 2:  # Second corner
            break

    # Next rows
    grid = [row]  # structure
    seen = set(row)  # fast lookup
    while len(seen) < len(graph):
        row = [next(node for node in graph[above] if node not in seen) for above in row]  # Unseen = below
        grid.append(row)
        seen.update(row)

    return grid


def part_1(data):
    graph = parse(data)
    grid = fill_grid(graph)
    w, h = len(grid[0]), len(grid)
    return grid[h // 2][w // 2]


# Part Two
def part_2(data, fixed, idx):
    graph = parse(data)
    grid = fill_grid(graph)
    coords = {
        n: complex(x, y) for y, row in enumerate(grid) for x, n in enumerate(row) if n in set(fixed.keys()) | {idx}
    }
    fixed = {i: complex(*p) for i, p in fixed.items()}
    sample = next(iter(fixed))
    for t in range(8):
        if t == 4:
            coords = {i: p.conjugate() for i, p in coords.items()}  # mirror
        coords = {i: p * 1j for i, p in coords.items()}  # rotate
        translation = fixed[sample] - coords[sample]  # translate
        coords = {i: p + translation for i, p in coords.items()}
        if all(coords[i] == p for i, p in fixed.items()):
            return int(coords[idx].real), int(coords[idx].imag)
    raise ValueError("No orientation matches the fixed nodes")


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day06-example.txt", expected=6)
    run(part_1, "data/day06-data.txt", expected=596)
    fixed = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
    run(part_2, "data/day06-example.txt", fixed=fixed, idx=7, expected=(12, 22))
    fixed = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    run(part_2, "data/day06-data.txt", fixed=fixed, idx=2026, expected=(46, 58))
