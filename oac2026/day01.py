# Advent of Code 2026, Day 1
# https://adventofcode.com/2026/day/01
from collections import defaultdict
from math import prod


def load_data(input_file: str):
    return map(int, open(input_file).read().strip().split("\n"))


# Part One
def part_1(input_file, n=3):
    ids = load_data(input_file)
    counts = defaultdict(int)
    for id in ids:
        counts[id] += 1
    sorted_ids = sorted(counts.keys(), key=lambda x: counts[x], reverse=True)
    top_3 = sorted_ids[:3]
    return prod(top_3)


# Part Two
def part_2(input_file, n=3):
    ids = load_data(input_file)
    counts = defaultdict(int)
    for id in ids:
        counts[id] += 1
    sorted_ids = sorted(counts.keys(), key=lambda x: counts[x])
    top_3 = sorted_ids[:3]
    return prod(top_3)


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day01-example.txt", expected=186276)
    run(part_1, "data/day01-data.txt", expected=65837772)
    run(part_2, "data/day01-example.txt", expected=193050)
    run(part_2, "data/day01-data.txt", expected=49776384)
