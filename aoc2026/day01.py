# Advent of Code 2026, Day 1
# https://adventofcode.com/2026/day/01
from collections import defaultdict
from math import prod


def load_data(input_file: str):
    return map(int, open(input_file).read().strip().split("\n"))


# Part One
def top(values, n, reverse=False):
    counts = defaultdict(int)
    for val in values:
        counts[val] += 1
    return sorted(counts.keys(), key=lambda val: counts[val], reverse=not reverse)[:n]


def part_1(input_file, n=3):
    ids = load_data(input_file)
    return prod(top(ids, n))


# Part Two
def part_2(input_file, n=3):
    ids = load_data(input_file)
    return prod(top(ids, n, reverse=True))


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day01-example.txt", expected=186276)
    run(part_1, "data/day01-data.txt", expected=65837772)
    run(part_2, "data/day01-example.txt", expected=193050)
    run(part_2, "data/day01-data.txt", expected=49776384)
