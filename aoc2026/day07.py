# Advent of Code 2026, Day 7
# https://adventofcode.com/2026/day/07

import re
from itertools import chain

import numpy as np

P_AT = re.compile(r"([A-Z]+) is at (\d+),(\d+)")
P_REL = re.compile(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)")
P_BTW = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")
GOAL = "SHOVEL"


def parse(data):
    at = {}
    rel = []
    btw = []
    for instr in data.split("\n"):
        if match := P_AT.fullmatch(instr):
            at[match.group(1)] = complex(int(match.group(2)), int(match.group(3)))
        elif match := P_REL.fullmatch(instr):
            rel.append((match.group(1), complex(int(match.group(2)), int(match.group(3))), match.group(4)))
        elif match := P_BTW.fullmatch(instr):
            btw.append(match.groups())
        else:
            raise ValueError(instr)
    return at, rel, btw


# Part One
def solve(at, rel, btw, goal):
    while goal not in at:
        for a, c, b in rel:
            if b in at:
                at[a] = at[b] + c
        for a, b, c in btw:
            if b in at and c in at:
                at[a] = (at[b] + at[c]) / 2
    return at, rel, btw


def part_1(data, goal):
    at, rel, btw = parse(data)
    at, rel, btw = solve(at, rel, btw, goal)
    return int(at[goal].real), int(at[goal].imag)


# Part Two

# failed attempt
# def solve2(at, rel, btw, goal):
#     n = 0
#     while n < len(at):
#         n = len(at)
#         for a, c, b in rel:
#             if b in at:
#                 at[a] = at[b] + c
#             if a in at:
#                 at[b] = at[a] - c
#         for a, b, c in btw:
#             if b in at and c in at:
#                 at[a] = (at[b] + at[c]) / 2
#             if a in at and c in at:
#                 at[b] = 2 * at[a] - at[c]
#             if a in at and b in at:
#                 at[c] = 2 * at[a] - at[b]
#     return at, rel, btw


def part_2(data, goal):
    at, rel, btw = parse(data)
    locations = sorted(set(at) | set(chain(*((a, b) for a, _, b in rel))) | set(chain(*btw)))
    lookup = {name: i for i, name in enumerate(locations)}
    n = len(lookup)

    rows = [[1 if i == lookup[a] else 0 for i in range(n)] for a in at.keys()]
    rows += [[1 if i == lookup[a] else -1 if i == lookup[b] else 0 for i in range(n)] for a, _, b in rel]
    rows += [
        [2 if i == lookup[a] else -1 if i == lookup[b] else -1 if i == lookup[c] else 0 for i in range(n)]
        for a, b, c in btw
    ]
    values = list(at.values()) + [c for _, c, _ in rel] + [0 for _ in btw]

    matrix = np.array(rows, dtype=float)
    values = np.array(values, dtype=complex)
    locations, _, _, _ = np.linalg.lstsq(matrix, values)

    loc = locations[lookup[goal]]
    return int(round(loc.real)), int(round(loc.imag))


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day07-example.txt", goal="SHOVEL", expected=(10185, 13797))
    run(part_1, "data/day07-data.txt", goal="SHOVEL", expected=(14770, 18422))
    run(part_2, "data/day07-data.txt", goal="X")
