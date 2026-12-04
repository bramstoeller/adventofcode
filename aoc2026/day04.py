# Advent of Code 2026, Day 4
# https://adventofcode.com/2026/day/04


def parse(data: str):
    return data.split("\n")


# Part One
def find_shortest_period(barcode: str):
    for period in range(1, len(barcode)):
        chars_per_offset = (set(barcode[i::period]) for i in range(period))
        if all(len(colors - {"?"}) <= 1 for colors in chars_per_offset):
            return period
    return len(barcode)


def part_1(data: str):
    barcodes = parse(data)
    return sum(find_shortest_period(b) for b in barcodes)


# Part Two
def part_2(data: str):
    barcode = "".join(parse(data))
    return find_shortest_period(barcode)


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day04-example1.txt", expected=16)
    run(part_1, "data/day04-data.txt", expected=8064)
    run(part_2, "data/day04-example2.txt", expected=16)
    run(part_2, "data/day04-data.txt", expected=1640)
