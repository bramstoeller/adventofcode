# Advent of Code 2026, Day 3
# https://adventofcode.com/2026/day/3


def load_data(input_file: str):
    lines = open(input_file).read().strip().split("\n")
    w, h = len(lines[0]), len(lines)
    corners = [(x, y) for x in range(w) for y in range(h) if lines[y][x] == "#"]
    return corners


# Part One
def part_1(input_file):
    corners = load_data(input_file)
    n = 0
    for lt in corners:
        for rt in [(x, y) for x, y in corners if y == lt[1] and x > lt[0]]:
            d = rt[0] - lt[0]
            for lb in [(x, y) for x, y in corners if x == lt[0] and y > lt[1] and y - lt[1] == d]:
                for _ in [(x, y) for x, y in corners if y == lb[1] and x == rt[0] and x - lb[0] == d]:
                    n += 1
    return n


# Part Two
def part_2(input_file):
    corners = load_data(input_file)

    n = 0
    lookup = {(x, y): i for i, (x, y) in enumerate(corners)}
    for i0, (x0, y0) in enumerate(corners):
        for i1, (x1, y1) in enumerate(corners[i0 + 1 :], start=i0 + 1):
            dx = x1 - x0
            dy = y1 - y0
            x2 = x0 + dx + dy
            y2 = y0 + dy - dx
            if i2 := lookup.get((x2, y2), 0) <= i1:
                continue
            x3 = x0 + dy
            y3 = y0 - dx
            if lookup.get((x3, y3), 0) <= i2:
                continue
            n += 1
    return n


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day03-example.txt", expected=2)
    run(part_1, "data/day03-data.txt", expected=329)
    run(part_2, "data/day03-example2.txt", expected=5)
    run(part_2, "data/day03-data.txt", expected=1622)
