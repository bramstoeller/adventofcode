# Advent of Code 2026, Day 4
# https://adventofcode.com/2026/day/04


def load_data(input_file: str):
    return open(input_file).read().strip().split("\n")


# Part One
def fill_instruction(barcode, pattern):
    n = len(pattern)
    p = list(pattern)
    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue
        if p[i % n] == "?":
            p[i % n] = barcode[i]
        elif p[i % n] != barcode[i]:
            return None
    return "".join(p)


def find_shortest_instruction(barcode):
    for n in range(1, len(barcode)):
        if match := fill_instruction(barcode, barcode[:n]):
            return match
    return barcode


def part_1(input_file):
    barcodes = load_data(input_file)
    return sum(len(find_shortest_instruction(b)) for b in barcodes)


# Part Two
def part_2(input_file):
    barcode = "".join(load_data(input_file))
    return len(find_shortest_instruction(barcode))


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day04-example.txt", expected=16)
    run(part_1, "data/day04-data.txt", expected=8064)
    run(part_2, "data/day04-example2.txt", expected=16)
    run(part_2, "data/day04-data.txt", expected=1640)
