# Advent of Code 2026, Day 5
# https://adventofcode.com/2026/day/05

"""
[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
"""

import re


def btn_add(a, b):
    return a * 10 + b


def btn_mul(a, b):
    return a * b


def btn_div(a, b):
    return a // b


def btn_replace(a, b, c):
    return int(str(a).replace(str(b), str(c)))


def btn_oct(a):
    return int(oct(a)[2:])


def btn_bksp(a):
    return a // 10


BUTTONS = {
    re.compile(r"\[(\d+)]"): btn_add,
    re.compile(r"\[\*(\d+)]"): btn_mul,
    re.compile(r"\[/(\d+)]"): btn_div,
    re.compile(r"\[(\d+)->(\d+)]"): btn_replace,
    re.compile(r"\[oct]"): btn_oct,
    re.compile(r"\[bksp]"): btn_bksp,
}


def parse(data: str):
    buttons = data.split(" ")
    actions = {}
    for btn in buttons:
        for pattern, func in BUTTONS.items():
            match = pattern.match(btn)
            if match:
                args = [int(x) for x in match.groups()]
                actions[btn] = (func, args)
                break
    return actions


# Part One
def part_1(data: str):
    buttons = parse(data)
    answers = set()
    for b1, (fn_1, args_1) in buttons.items():
        for b2, (fn_2, args_2) in buttons.items():
            for b3, (fn_3, args_3) in buttons.items():
                x0 = 0
                x1 = fn_1(x0, *args_1)
                x2 = fn_2(x1, *args_2)
                x3 = fn_3(x2, *args_3)
                answers.add(x3)
    return sum(answers)


# Part Two
def rec_btn(x, buttons):
    answers = set()
    for b, (fn, args) in buttons.items():
        y = fn(x, *args)
        if len(str(y)) > 4:
            continue
        answers.add(y)
    return answers


def part_2(data: str):
    buttons = parse(data)
    answers: set[int] = set()
    while True:
        new_answers = set()
        for x in answers or {0}:
            new_answers.update(rec_btn(x, buttons))
        if new_answers == answers:
            break
        answers = new_answers
    return sum(answers)


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day05-example.txt", expected=4268)
    run(part_1, "data/day05-data.txt", expected=23055)
    run(part_2, "data/day05-example.txt", expected=35332647)
    run(part_2, "data/day05-data.txt")
