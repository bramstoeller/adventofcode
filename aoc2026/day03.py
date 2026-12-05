# Advent of Code 2026, Day 3
# https://adventofcode.com/2026/day/3


def parse(data: str):
    lines = data.split("\n")
    corners = [complex(x, y) for y, line in enumerate(lines) for x, c in enumerate(line) if c == "#"]
    return corners


# Part One
def part_1(data: str):
    corners = parse(data)
    n = 0
    lookup = set(corners)
    for i, p0 in enumerate(corners):
        for p1 in corners[i + 1 :]:
            d = p1 - p0
            if d.imag != 0:
                continue
            if p0 + d * 1j in lookup and p1 + d * 1j in lookup:
                n += 1
    return n


# Part Two
def part_2(data: str):
    corners = parse(data)
    n = 0
    lookup = set(corners)
    for i, p0 in enumerate(corners):
        for p1 in corners[i + 1 :]:
            d = p1 - p0
            if d.real <= 0:
                continue
            if p0 + d * 1j in lookup and p1 + d * 1j in lookup:
                n += 1
    return n


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day03-example1.txt", expected=[1, 1, 1, 1, 2, 2, 2, 2, 5, 30])
    run(part_1, "data/day03-data.txt", expected=329)
    run(part_2, "data/day03-example2.txt", expected=[1, 1, 1, 1, 6, 6, 5, 196])
    run(part_2, "data/day03-data.txt", expected=1622)
