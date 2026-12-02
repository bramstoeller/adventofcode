# Advent of Code 2026, Day 2
# https://adventofcode.com/2026/day/2
from collections import defaultdict

PATTERN = "roygbv"
START = "r"
N = len(PATTERN)


def load_data(input_file: str):
    return open(input_file).read().strip("\n")


# Part One
def dist(c1, c2):
    x1 = PATTERN.index(c1)
    x2 = PATTERN.index(c2)
    return (x2 - x1) if (x2 > x1) else (x2 - x1) + N


def part_1(input_file, program=None):
    program = START + (program if program else load_data(input_file))
    return sum(map(dist, program[:-1], program[1:]))


# Part Two
def count_values(values):
    counts = defaultdict(int)
    for val in values:
        counts[val] += 1
    return counts


def part_2(input_file, program=None):
    program = START + (program if program else load_data(input_file))
    counts = count_values(program)
    colors = set(counts.keys())
    current = START
    distance = 0
    while True:
        distance += (counts[current] - 1) * N
        colors.remove(current)
        if not colors:
            break
        current, d = max(((c, dist(current, c)) for c in colors), key=lambda x: x[1])
        distance += d
    return distance


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, program="obbvb", expected=16)
    run(part_1, program="roygbv", expected=11)
    run(part_1, program="vbgyor", expected=30)
    run(part_1, program="vvvvvv", expected=35)
    run(part_1, "data/day02-data.txt")
    run(part_2, program="rybryb", expected=32)
    run(part_2, program="vrvbvg", expected=33)
    run(part_2, program="groovyyoyo", expected=55)
    run(part_2, program="roygbvroygbvroygbv", expected=103)
    run(part_2, "data/day02-data.txt")
