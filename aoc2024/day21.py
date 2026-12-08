# Advent of Code 2024, Day 21
# https://adventofcode.com/2024/day/21
from functools import lru_cache

NUM_PAD = {c: x + y * 1j for y, row in enumerate(["789", "456", "123", " 0A"]) for x, c in enumerate(row) if c != " "}
DIR_PAD = {c: x + y * 1j for y, row in enumerate([" ^A", "<v>"]) for x, c in enumerate(row) if c != " "}


def load_data(input_file: str):
    return open(input_file).read().strip().split("\n")


# Part One


def find_path(code, n, pad):
    positions = set(pad.values())
    current = "A"
    goals = [pad[c] for c in current + code]
    moves = ""
    for a, b in zip(goals[:-1], goals[1:]):
        d = b - a
        h = (">" if d.real > 0 else "<") * int(abs(d.real))
        v = ("v" if d.imag > 0 else "^") * int(abs(d.imag))
        h_first = (d.real < 0 and b.real + a.imag * 1j in positions) or a.real + b.imag * 1j not in positions
        move = (h + v if h_first else v + h) + "A"
        if n > 0:
            moves += find_path(move, n - 1, DIR_PAD)
        else:
            moves += move
    return moves


def part_1(input_file):
    data = load_data(input_file)
    paths = [find_path(code, 2, NUM_PAD) for code in data]
    return sum(len(path) * int(code[:-1]) for path, code in zip(paths, data))


# Part Two
@lru_cache
def path_length(code, n, number_pad=True):
    pad = NUM_PAD if number_pad else DIR_PAD
    positions = set(pad.values())
    current = "A"
    goals = [pad[c] for c in current + code]
    moves = 0
    for a, b in zip(goals[:-1], goals[1:]):
        d = b - a
        h = (">" if d.real > 0 else "<") * int(abs(d.real))
        v = ("v" if d.imag > 0 else "^") * int(abs(d.imag))
        h_first = (d.real < 0 and b.real + a.imag * 1j in positions) or a.real + b.imag * 1j not in positions
        move = (h + v if h_first else v + h) + "A"
        if n > 0:
            moves += path_length(move, n - 1, number_pad=False)
        else:
            moves += len(move)
    return moves


def part_2(input_file):
    data = load_data(input_file)
    return sum(path_length(code, 25) * int(code[:-1]) for code in data)


if __name__ == "__main__":
    from utils import run

    run(part_1, "data/day21-example.txt", expected=126384)
    run(part_1, "data/day21-data.txt", expected=212488)
    run(part_2, "data/day21-data.txt")
