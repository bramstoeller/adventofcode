# Advent of Code 2026, Day 3
# https://adventofcode.com/2026/day/3


def parse(data: str):
    lines = data.split("\n")
    w, h = len(lines[0]), len(lines)
    corners = [(x, y) for y in range(h) for x in range(w) if lines[y][x] == "#"]
    return corners


# Part One
def part_1(data: str):
    corners = parse(data)
    n = 0
    lookup = set(corners)
    for i, (x0, y0) in enumerate(corners):
        for x1, y1 in corners[i + 1 :]:
            if y1 > y0:
                continue
            d = x1 - x0
            x2, y2 = x1, y1 + d
            x3, y3 = x0, y0 + d
            if (x2, y2) in lookup and (x3, y3) in lookup:
                n += 1
    return n


# Part Two
def part_2(data: str):
    corners = parse(data)

    n = 0
    lookup = {(x, y): i for i, (x, y) in enumerate(corners)}
    for i, (x0, y0) in enumerate(corners):
        for x1, y1 in corners[i + 1 :]:
            if y1 <= y0:
                continue
            dx, dy = x1 - x0, y1 - y0
            x2, y2 = x0 + dx + dy, y0 + dy - dx
            x3, y3 = x0 + dy, y0 - dx
            if lookup.get((x2, y2), 0) > i and lookup.get((x3, y3), 0) > i:
                n += 1
    return n


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day03-example1.txt", expected=[1, 1, 1, 1, 2, 2, 2, 2, 5, 30])
    run(part_1, "data/day03-data.txt", expected=329)
    run(part_2, "data/day03-example2.txt", expected=[1, 1, 1, 1, 6, 6, 5, 196])
    run(part_2, "data/day03-data.txt", expected=1622)
