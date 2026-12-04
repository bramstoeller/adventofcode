# Advent of Code 2026, Day 4
# https://adventofcode.com/2026/day/04


def load_data(input_file: str):
    return open(input_file).read().strip().split("\n")


# Part One
def find_shortest_period(barcode: str):
    for period in range(1, len(barcode)):
        chars_at_pos = (set(barcode[i::period]) for i in range(period))
        if all(len(c - {"?"}) <= 1 for c in chars_at_pos):
            return period
    return len(barcode)


def part_1(input_file):
    barcodes = load_data(input_file)
    return sum(find_shortest_period(b) for b in barcodes)


# Part Two
def part_2(input_file):
    barcode = "".join(load_data(input_file))
    return find_shortest_period(barcode)


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day04-example.txt", expected=16)
    run(part_1, "data/day04-data.txt", expected=8064)
    run(part_2, "data/day04-example2.txt", expected=16)
    run(part_2, "data/day04-data.txt", expected=1640)
