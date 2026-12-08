# Advent of Code 2024, Day 21
# https://adventofcode.com/2024/day/21
from functools import cache
from itertools import pairwise

from utils import run

NUM_PAD = {c: (x, y) for y, row in enumerate(["789", "456", "123", " 0A"]) for x, c in enumerate(row)}
DIR_PAD = {c: (x, y) for y, row in enumerate([" ^A", "<v>"]) for x, c in enumerate(row)}


def load_data(input_file: str):
    return open(input_file).read().strip().split("\n")


# Part One
@cache
def path_length(code, depth, number_pad=True):
    if depth == 0:
        return len(code)
    pad = NUM_PAD if number_pad else DIR_PAD
    gap = pad[" "]
    total = 0
    for (ax, ay), (bx, by) in pairwise(pad[c] for c in "A" + code):
        h = (">" if bx > ax else "<") * abs(bx - ax)
        v = ("v" if by > ay else "^") * abs(by - ay)
        h_first = (bx < ax and (bx, ay) != gap) or (ax, by) == gap
        path = (h + v if h_first else v + h) + "A"
        total += path_length(path, depth - 1, number_pad=False)
    return total


def part_1(input_file):
    data = load_data(input_file)
    return sum(path_length(code, 3) * int(code[:-1]) for code in data)


# Part Two
def part_2(input_file):
    data = load_data(input_file)
    return sum(path_length(code, 26) * int(code[:-1]) for code in data)


if __name__ == "__main__":
    run(part_1, "data/day21-example.txt", expected=126384)
    run(part_1, "data/day21-data.txt", expected=212488)
    run(part_2, "data/day21-data.txt", expected=258263972600402)
