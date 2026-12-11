# Advent of Code 2026, Day 11
# https://adventofcode.com/2026/day/11
from utils import download_puzzle_input, run


def parse(data):
    for instr in data.split("\n"):
        expr = instr.split("=")[-1].strip()
        expr, cond = expr.split(" if ") if " if " in expr else (expr, None)
        a, op, b = expr.split()
        sign = 1 if op == "+" else -1
        sign, const = (1, sign * int(b)) if a == "acc" else (sign, int(a))
        if cond is not None:
            _, cmp, threshold = cond.split()
            cond = (cmp, int(threshold))
        yield sign, const, cond


# Part One
def solve_forward(instr, x):
    sign, val, cond = instr
    y = sign * x + val
    if cond is None:
        return y
    cmp, threshold = cond
    hold = x > threshold if cmp == ">" else x < threshold
    return y if hold else x


def part_1(data, start):
    instructions = parse(data)
    x = start
    for instr in instructions:
        x = solve_forward(instr, x)
    return x


# Part Two
def solve_backwards_range(instr, y_min, y_max):
    sign, val, cond = instr
    x_min, x_max = sorted((sign * (y_min - val), sign * (y_max - val)))
    if cond is None:
        return [(x_min, x_max)]
    cmp, threshold = cond
    ranges = []
    if cmp == ">":
        if x_max > threshold:
            ranges.append((max(x_min, threshold + 1), x_max))
        if y_min <= threshold:
            ranges.append((y_min, min(y_max, threshold)))
    else:
        if x_min < threshold:
            ranges.append((x_min, min(x_max, threshold - 1)))
        if y_max >= threshold:
            ranges.append((max(y_min, threshold), y_max))
    return ranges


def join_ranges(ranges):
    merged = []
    for x0, x1 in sorted(ranges):
        if merged and x0 == merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], x1)
        else:
            merged.append((x0, x1))
    return merged


def part_2(data, result):
    instructions = reversed(list(parse(data)))
    options = [(result, result)]
    for instr in instructions:
        open_set = join_ranges(options)
        options = []
        for y_min, y_max in open_set:
            options += solve_backwards_range(instr, y_min, y_max)
    return sum((x1 - x0 + 1) for x0, x1 in options)


if __name__ == "__main__":
    download_puzzle_input()
    run(part_1, "data/day11-example.txt", start=2026, expected=3545)
    run(part_1, "data/day11-data.txt", start=2026, expected=3475220307)
    run(part_2, "data/day11-example.txt", result=2026, expected=40)
    run(part_2, "data/day11-data.txt", result=2026, expected=144448761156520)
