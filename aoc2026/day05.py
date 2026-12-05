# Advent of Code 2026, Day 5
# https://adventofcode.com/2026/day/05

"""
[A]:    When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.)
        So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time
        would change the value to 33.
[*A]:   When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would
        leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]:   When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7]
        would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101,
        pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the
        value to 8.
[oct]:  When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently
        shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to
        255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit,
        the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2;
        pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
"""

import re
from itertools import product

BUTTON_TYPES = {
    re.compile(r"\[(\d+)]"): lambda x, a: int(str(x) + str(a)),
    re.compile(r"\[\*(\d+)]"): lambda x, a: x * a,
    re.compile(r"\[/(\d+)]"): lambda x, a: x // a,
    re.compile(r"\[(\d+)->(\d+)]"): lambda x, a, b: int(str(x).replace(str(a), str(b))),
    re.compile(r"\[oct]"): lambda x: int(oct(x)[2:]),
    re.compile(r"\[bksp]"): lambda x: x // 10,
}


def parse(data):
    buttons = data.split(" ")
    actions = []
    for btn in buttons:
        for pattern, func in BUTTON_TYPES.items():
            match = pattern.match(btn)
            if match:
                actions.append((func, tuple(int(x) for x in match.groups())))
                break
    # Add noop button if none exists
    if not any(fn(0, *args) == 0 for fn, args in actions):
        actions.append((lambda x: x, ()))
    return actions


# Part One
def part_1(data):
    buttons = parse(data)
    answers = set()
    for program in product(buttons, repeat=3):
        x = 0
        for fn, args in program:
            x = fn(x, *args)
        answers.add(x)
    return sum(answers)


# Part Two
def each_btn(x, buttons):
    answers = set()
    for fn, args in buttons:
        y = fn(x, *args)
        answers.add(y)
    return answers


def part_2(data):
    buttons = parse(data)
    answers = {0}
    seen = set()
    while todo := answers - seen:
        for x in todo:
            answers.update(x for x in each_btn(x, buttons) if x <= 9999)
        seen |= todo
    return sum(answers)


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day05-example.txt", expected=4268)
    run(part_1, "data/day05-data.txt", expected=23055)
    run(part_2, "data/day05-example.txt", expected=35332647)
    run(part_2, "data/day05-data.txt", expected=38595490)
