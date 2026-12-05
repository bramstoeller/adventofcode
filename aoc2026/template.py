# Advent of Code 2026, Day 0
# https://adventofcode.com/2026/day/0


def parse(data: str):
    return data.split("\n")


# Part One
def part_1(data: str):
    _lines = parse(data)
    return 0


# Part Two
def part_2(data: str):
    _lines = parse(data)
    return 0


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day00-example1.txt", expected=0)
    run(part_1, "data/day00-data.txt")
    run(part_2, "data/day00-example2.txt", expected=0)
    run(part_2, "data/day00-data.txt")
