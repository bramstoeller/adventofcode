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
def find_node(graph, nodes, connections, neighbour=None):
    if neighbour:
        nodes = nodes & graph[neighbour]
    return next((node for node in nodes if len(graph[node]) == connections), None)


def grid_size(plan):
    w = int(max(p.real for p in plan.values()) + 1)
    h = int(max(p.imag for p in plan.values()) + 1)
    return w, h


def place_nodes(graph):
    open_set = set(graph.keys())
    current = find_node(graph, open_set, 2)
    open_set.remove(current)
    pos = 0j
    plan = {current: pos}
    directions = [1, 1j, -1, -1j]
    while True:
        border = find_node(graph, open_set, 3, current)
        current = border or find_node(graph, open_set, 2, current)  # corner
        if current is None:
            break
        pos += directions[0]
        plan[current] = pos
        if border is None:
            directions.pop(0)
        open_set.remove(current)

    # Fill grid
    w, h = grid_size(plan)
    lookup = {p: i for i, p in plan.items()}
    for i in range(1, w - 1):
        for j in range(1, h - 1):
            pos = complex(i, j)
            top, left, top_left = (lookup[pos - n] for n in (1j, 1, 1 + 1j))
            (node,) = (graph[top] & graph[left]) - {top_left}
            plan[node] = pos
            lookup[pos] = node
    return plan, lookup


def part_1(data):
    graph = parse(data)
    plan, lookup = place_nodes(graph)
    w, h = grid_size(plan)
    center = complex(w // 2, h // 2)
    return lookup[center]


# Part Two
def part_2(data, fixed, idx):
    graph = parse(data)
    plan, _lookup = place_nodes(graph)
    plan = {i: plan[i] for i in list(fixed.keys()) + [idx]}
    fixed = {i: complex(*p) for i, p in fixed.items()}
    sample = next(iter(fixed))
    for t in range(8):
        if t == 4:
            plan = {i: p.conjugate() for i, p in plan.items()}  # mirror
        plan = {i: p * 1j for i, p in plan.items()}  # rotate
        translation = fixed[sample] - plan[sample]  # translate
        plan = {i: p + translation for i, p in plan.items()}
        if all(plan[i] == p for i, p in fixed.items()):
            return int(plan[idx].real), int(plan[idx].imag)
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
