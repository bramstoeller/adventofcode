# Advent of Code 2026, Day 4
# https://adventofcode.com/2026/day/04


def load_data(input_file: str):
    return open(input_file).read().strip().split("\n")


# Part One


def fuzzy_starts_with(barcode: str, instr: str):
    return all(b == "?" or b == i for b, i in zip(barcode, instr))


def fuzzy_match(barcode: str, instr: str):
    instr = instr * (len(barcode) // len(instr) + 1)
    return all(b == "?" or b == i for b, i in zip(barcode, instr))


def find_min_instr(barcode):
    colors = set(barcode) - {"?"}
    if not colors:
        return "x"

    n = len(barcode)
    candidates = [""]
    for i in range(n):
        new_candidates = []
        cc = colors if barcode[i] == "?" else [barcode[i]]
        for char in cc:
            new_candidates += [instr + char for instr in candidates if fuzzy_starts_with(barcode, instr + char)]
        candidates = [x for x in new_candidates]
        for instr in candidates:
            if fuzzy_match(barcode, instr):
                return instr

    return barcode


def part_1(input_file):
    barcodes = load_data(input_file)
    return sum(len(find_min_instr(b)) for b in barcodes)


# Part Two
def get_parts(barcode, n):
    parts = ((i, barcode[i : i + n]) for i in range(len(barcode) - n))
    parts = (p[(i % n) - n :] + p[: (i % n) - n] for i, p in parts)
    return parts


def find_match(barcode, pattern):
    n = len(pattern)
    p = list(pattern)
    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue
        if p[i % n] == "?":
            p[i % n] = barcode[i]
        if p[i % n] != barcode[i]:
            return None
    return "".join(p)


def part_2(input_file):
    barcode = "".join(load_data(input_file))
    for n in range(1, len(barcode)):
        parts = get_parts(barcode, n)
        for p in parts:
            match = find_match(barcode, p)
            if match:
                return len(match)


if __name__ == "__main__":
    from utils import download_puzzle_input, run

    download_puzzle_input()
    run(part_1, "data/day04-example.txt", expected=16)
    run(part_1, "data/day04-data.txt")
    run(part_2, "data/day04-example2.txt", expected=16)
    run(part_2, "data/day04-data.txt")
