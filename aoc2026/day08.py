# Advent of Code 2026, Day 8
# https://adventofcode.com/2026/day/08
from math import sqrt, floor

from aoc2026.utils import download_puzzle_input, run


def parse(data):
    seed_str, start_str, len_str = data.split("\n")
    return seed_str.split(" ")[-1], int(start_str.split(" ")[-1]) - 1, int(len_str.split(" ")[-1])


# Part One
def make(seed, n):
    step = 0
    while len(seed) < n:
        seed += "".join(reversed(seed[step : 2 * step + 1]))
        step += 1
    return seed


def part_1(data):
    seed, start, length = parse(data)
    x = make(seed, start + length)
    return x[start : start + length]


# Part Two
def find_origin(idx, n):
    steps = 0 if idx < n else 1 if idx == n else floor((sqrt(8 * (idx - n) + 1) - 1) / 2 + 1)
    while steps > 0:
        prev_len = n + (steps * (steps - 1)) // 2
        idx = 2 * (steps - 1) - (idx - prev_len)
        steps = 0 if idx < n else 1 if idx == n else floor((sqrt(8 * (idx - n) + 1) - 1) / 2 + 1)
    return idx


def part_2(data):
    seed, start, length = parse(data)
    start += 100000000000000
    return "".join(seed[find_origin(i, len(seed))] for i in range(start, start + length))


if __name__ == "__main__":
    download_puzzle_input()
    run(part_1, "data/day08-example.txt", expected="dceacbed")
    run(part_1, "data/day08-data.txt")
    run(part_2, "data/day08-example.txt", expected="edebcaac")
    run(part_2, "data/day08-data.txt")
