# Advent of Code 2024, Day 24
# https://adventofcode.com/2024/day/24
from utils import run

fn = {
    "AND": lambda a, b: a and b,
    "OR": lambda a, b: a or b,
    "XOR": lambda a, b: a != b,
}


def load_data(input_file: str):
    input_str, gate_str = open(input_file).read().strip().split("\n\n")
    input_list = [i.split(": ") for i in input_str.splitlines()]
    inputs = {k: bool(int(v)) for k, v in input_list}
    gate_list = [g.split(" -> ") for g in gate_str.splitlines()]
    gates = {k: v.split(" ") for v, k in gate_list}
    return inputs, gates


# Part One
def part_1(input_file):
    inputs, gates = load_data(input_file)
    nodes = {k: None for k in gates}
    nodes.update(inputs)
    while None in nodes.values():
        for node, value in nodes.items():
            if value is not None:
                continue
            a, op, b = gates[node]
            if nodes[a] is not None and nodes[b] is not None:
                nodes[node] = fn[op](nodes[a], nodes[b])
    total = 0
    for k, v in nodes.items():
        if k[0] != "z":
            continue
        total += int(v) << int(k[1:])

    return total


# Part Two
def solve0(inputs, gates):
    nodes = {k: None for k in gates}
    nodes.update(inputs)
    while None in nodes.values():
        for node, value in nodes.items():
            if value is not None:
                continue
            a, op, b = gates[node]
            if nodes[a] is not None and nodes[b] is not None:
                nodes[node] = fn[op](nodes[a], nodes[b])
    return {k: v for k, v in nodes.items() if k[0] == "z"}


def solve1(x, y, gates, x_bits, y_bits):
    inputs = {f"x{i:02d}": bool((x >> i) & 1) for i in range(x_bits)}
    inputs |= {f"y{i:02d}": bool((y >> i) & 1) for i in range(y_bits)}
    nodes = solve0(inputs, gates)
    z = sum(int(v) << int(k[1:]) for k, v in nodes.items())
    return z


def part_2(input_file):
    inputs, gates = load_data(input_file)
    x_bits = max(int(k[1:]) for k in inputs if k[0] == "x") + 1
    y_bits = max(int(k[1:]) for k in inputs if k[0] == "y") + 1
    for i in range(x_bits):
        x = 1 << i
        if solve1(x, 0, gates, x_bits, y_bits) != x:
            print("x", i)
    for i in range(y_bits):
        y = 1 << i
        if solve1(0, y, gates, x_bits, y_bits) != y:
            print("y", i)


if __name__ == "__main__":
    run(part_1, "data/day24-example.txt", expected=2024)
    run(part_1, "data/day24-data.txt", expected=50411513338638)
    run(part_2, "data/day24-data.txt")
