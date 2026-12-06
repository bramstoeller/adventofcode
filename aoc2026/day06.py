# Advent of Code 2026, Day 6
# https://adventofcode.com/2026/day/06

from collections import defaultdict


def parse(data):
    lines = data.split("\n")
    graph = defaultdict(set)
    for line in lines:
        a, b = line.split("-")
        nb = map(int, b.split(","))
        a = int(a)
        for n in nb:
            graph[n].add(a)
            graph[a].add(n)
    return graph


def find_corner(graph, nodes, connected=None):
    if connected:
        nodes = nodes & set(graph[connected])
    try:
        return next(node for node in nodes if len(graph[node]) == 2)
    except StopIteration:
        return None


def find_border(graph, nodes, connected=None):
    if connected:
        nodes = nodes & set(graph[connected])
    try:
        return next(node for node in nodes if len(graph[node]) == 3)
    except StopIteration:
        return None


def place_nodes(graph):
    open_set = set(graph.keys())
    current = find_corner(graph, open_set)
    pos = complex(0, 0)
    plan = {current: pos}
    directions = [complex(1, 0), complex(0, 1), complex(-1, 0), complex(0, -1)]

    # Find corners and borders
    while True:
        nxt = find_border(graph, open_set, current)
        if nxt:
            current = nxt
            pos += directions[0]
            plan[current] = pos
        else:
            current = find_corner(graph, open_set, current)
            if not current:
                break
            pos += directions[0]
            plan[current] = pos
            directions.pop(0)
        open_set.remove(current)

    # Fill grid
    w = int(max(p.real for p in plan.values()) + 1)
    h = int(max(p.imag for p in plan.values()) + 1)
    lookup = {p: i for i, p in plan.items()}
    for i in range(1, w - 1):
        for j in range(1, h - 1):
            pos = complex(i, j)
            top = lookup[complex(i, j - 1)]
            left = lookup[complex(i - 1, j)]
            top_left = lookup[complex(i - 1, j - 1)]
            node = graph[top] & graph[left] - {top_left}
            assert len(node) == 1
            n = node.pop()
            plan[n] = pos
            lookup[pos] = n
    return plan, lookup


# Part One
def part_1(data):
    graph = parse(data)
    plan, lookup = place_nodes(graph)
    w = int(max(p.real for p in plan.values()) + 1)
    h = int(max(p.imag for p in plan.values()) + 1)
    center = complex(w // 2, h // 2)
    return lookup[center]


# Part Two
def part_2(data, fixed, idx):
    graph = parse(data)
    plan, _ = place_nodes(graph)
    fixed = [(i, complex(real, imag)) for i, (real, imag) in fixed.items()]
    for t in range(8):
        d = fixed[0][1] - plan[fixed[0][0]]
        plan = {i: p + d for i, p in plan.items()}
        test = [plan[i] == p for i, p in fixed]
        print(t, test)
        if all(test):
            return int(plan[idx].real), int(plan[idx].imag)
        if t % 2 == 1:
            plan = {i: p * -1 for i, p in plan.items()}
        else:
            plan = {i: p * 1j for i, p in plan.items()}


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day06-example1.txt", expected=6)
    run(part_1, "data/day06-data.txt", expected=596)
    # run(part_2, "data/day06-example1.txt", expected=0)
    fixed = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    run(part_2, "data/day06-data.txt", fixed=fixed, idx=2026)
