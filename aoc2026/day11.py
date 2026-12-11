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
    if op == "+":
        if a == "acc":
            y = x + int(b)
        elif b == "acc":
            y = x + int(a)
        else:
            raise ValueError(f"[+] {instr}")
    elif op == "-":
        if a == "acc":
            y = x - int(b)
        elif b == "acc":
            y = int(a) - x
        else:
            raise ValueError(f"[-] {instr}")
    else:
        raise ValueError(f"[{op}] {instr}")
    if cond is True:
        return y
    a, op, b = cond.split()
    assert a == "acc"
    if op == ">":
        return y if x > int(b) else x
    elif op == "<":
        return y if x < int(b) else x
    else:
        raise ValueError(f"[{op}] {instr}")


def part_1(data, start):
    instructions = parse(data)
    x = start
    print(f"{start=}")
    for instr in instructions:
        y = solve_forward(instr, x)
        # print(instr.replace("acc =", f"{y} =").replace("acc", f"{x}"))
        x = y
    return y


# Part Two
def solve(instr, y):
    expr = instr.split("=")[-1].strip()
    expr, cond = expr.split(" if ") if " if " in expr else (expr, True)
    a, op, b = expr.split()
    if op == "+":
        if a == "acc":
            x = y - int(b)
        elif b == "acc":
            x = y - int(a)
        else:
            raise ValueError(f"[+] {instr}")
    elif op == "-":
        if a == "acc":
            x = y + int(b)
        elif b == "acc":
            x = int(a) - y
        else:
            raise ValueError(f"[-] {instr}")
    else:
        raise ValueError(f"[{op}] {instr}")
    if cond is True:
        return {x}
    a, op, b = cond.split()
    assert a == "acc"
    options = set()
    if op == ">":
        if x > int(b):
            options.add(x)
        if y <= int(b):
            options.add(y)
    elif op == "<":
        if x < int(b):
            options.add(x)
        if y >= int(b):
            options.add(y)
    else:
        raise ValueError(f"[{op}] {instr}")
    return options


def part_2(data, result):
    instructions = list(reversed(parse(data)))
    print()
    print(f"{result=}")
    open_set = {(0, result)}
    closed_set = set()
    options = set()
    max_i = 0
    while open_set:
        i, y = open_set.pop()
        closed_set.add((i, y))
        instr = instructions[i]
        try:
            for x in solve(instr, y):
                # print(instr.replace("acc =", f"{y} =").replace("acc", f"{x}"))
                if i + 1 < len(instructions):
                    if (i + 1, x) not in closed_set:
                        open_set.add((i + 1, x))
                else:
                    options.add(x)
                if i > max_i:
                    max_i = i
                    print(f"{i}/{len(instructions)}")
        except ValueError:
            print(instr)
            raise
    return len(options)


if __name__ == "__main__":
    download_puzzle_input()
    run(part_1, "data/day11-example.txt", start=2026, expected=3545)
    run(part_1, "data/day11-data.txt", start=2026)
    run(part_2, "data/day11-example.txt", result=2026, expected=40)
    run(part_2, "data/day11-data.txt", result=2026)
