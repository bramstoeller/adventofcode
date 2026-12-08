# Advent of Code 2026, Day 8
# https://adventofcode.com/2026/day/08
from math import isqrt

from aoc2026.utils import download_puzzle_input, run


def parse(data):
    seed, start, length = (line.split(" ")[-1] for line in data.split("\n"))
    return seed, int(start) - 1, int(length)


# Part One
def make_lookup(seed, n):
    step = 0
    while len(seed) < n:
        seed += seed[step : 2 * step + 1][::-1]
        step += 1
    return seed


def part_1(data):
    seed, start, length = parse(data)
    lookup = make_lookup(seed, start + length)
    return lookup[start : start + length]


# Part Two
def min_steps(idx, n):
    return 0 if idx < n else (isqrt(8 * (idx - n) + 1) + 1) // 2


def find_origin(idx, n):
    while steps := min_steps(idx, n):
        start = n + (steps * (steps - 1)) // 2
        offset = idx - start
        idx = 2 * (steps - 1) - offset
    return idx


def part_2(data):
    seed, start, length = parse(data)
    start += 100000000000000
    origins = (find_origin(i, len(seed)) for i in range(start, start + length))
    return "".join(seed[i] for i in origins)


if __name__ == "__main__":
    download_puzzle_input()
    run(part_1, "data/day08-example.txt", expected="dceacbed")
    run(part_1, "data/day08-data.txt", expected="mfbscpmknbskmfbs")
    run(part_2, "data/day08-example.txt", expected="edebcaac")
    run(part_2, "data/day08-data.txt", expected="kcpmmksbnkcpbfmb")
