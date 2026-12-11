# Advent of Code 2026, Day 11
# https://adventofcode.com/2026/day/11
from utils import download_puzzle_input, run


def parse(data):
    return list(data.split("\n"))


# Part One
def solve_forward(instr, x):
    expr = instr.split("=")[-1].strip()
    expr, cond = expr.split(" if ") if " if " in expr else (expr, True)
    a, op, b = expr.split()
    assert op in "+-" and "acc" in (a, b), instr
    if op == "+":
        y = x + int(b if a == "acc" else a)
    else:
        y = x - int(b) if a == "acc" else int(a) - x
    if cond is True:
        return y
    a, op, b = cond.split()
    assert a == "acc" and op in "<>", instr
    cond = x > int(b) if op == ">" else x < int(b)
    return y if cond else x


def part_1(data, start):
    instructions = parse(data)
    x = start
    print(f"{start=}")
    for instr in instructions:
        y = solve_forward(instr, x)
        x = y
    return y


# Part Two
def solve_backwards(instr, y):
    expr = instr.split("=")[-1].strip()
    expr, cond = expr.split(" if ") if " if " in expr else (expr, True)
    a, op, b = expr.split()
    assert op in "+-" and "acc" in (a, b), instr
    if op == "+":
        x = y - int(b if a == "acc" else a)
    else:
        x = y + int(b) if a == "acc" else int(a) - y
    if cond is True:
        return {x}
    a, op, b = cond.split()
    assert a == "acc" and op in "<>", instr
    b = int(b)
    options = set()
    if op == ">":
        if x > b:
            options.add(x)
        if y <= b:
            options.add(y)
    else:
        if x < b:
            options.add(x)
        if y >= b:
            options.add(y)
    return options


def solve_backwards_single(expr, y):
    a, op, b = expr.split()
    assert op in "+-" and "acc" in (a, b)
    if op == "+":
        x = y - int(b if a == "acc" else a)
    else:
        x = y + int(b) if a == "acc" else int(a) - y
    return x


def solve_backwards_range(instr, y_min, y_max):
    expr = instr.split("=")[-1].strip()
    expr, cond = expr.split(" if ") if " if " in expr else (expr, True)
    x1 = solve_backwards_single(expr, y_min)
    x2 = solve_backwards_single(expr, y_max)
    x_min, x_max = min(x1, x2), max(x1, x2)
    if cond is True:
        return {(x_min, x_max)}
    a, op, b = cond.split()
    assert a == "acc" and op in "<>", instr
    b = int(b)
    options = set()
    if op == ">":
        if x_max > b:
            options.add((max(x_min, b + 1), x_max))
        if y_min <= b:
            options.add((y_min, min(y_max, b)))
    else:
        if x_min < b:
            options.add((x_min, min(x_max, b - 1)))
        if y_max >= b:
            options.add((max(y_min, b), y_max))
    return options


def part_2(data, result):
    instructions = list(reversed(parse(data)))
    print()
    print(f"{result=}")
    options = {(result, result)}
    for i, instr in enumerate(instructions):
        open_set = options
        options = set()
        try:
            for y_min, y_max in open_set:
                for x_min, x_max in solve_backwards_range(instr, y_min, y_max):
                    # print(instr.replace("acc =", f"{y} =").replace("acc", f"{x}"))
                    options.add((x_min, x_max))
        except ValueError:
            print(instr)
            raise
        options = sorted(options)
        print(f"{i + 1}/{len(instructions)}: {options}")
        opt_list = [options.pop(0)]
        while options:
            x = options.pop(0)
            if x[0] == opt_list[-1][1] + 1:
                opt_list[-1] = (opt_list[-1][0], x[1])
            else:
                opt_list.append(x)
        options = opt_list
        print(f"{i + 1}/{len(instructions)}: {len(options)}")
    return sum((x1 - x0 + 1) for x0, x1 in options)


if __name__ == "__main__":
    download_puzzle_input()
    # run(part_1, "data/day11-example.txt", start=2026, expected=3545)
    # run(part_1, "data/day11-data.txt", start=2026)
    run(part_2, "data/day11-example.txt", result=2026, expected=40)
    run(part_2, "data/day11-data.txt", result=2026)
