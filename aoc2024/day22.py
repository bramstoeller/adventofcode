# Advent of Code 2024, Day 22
# https://adventofcode.com/2024/day/22
from collections import deque, defaultdict

from utils import run


def load_data(input_file: str):
    return map(int, open(input_file).read().strip().split("\n"))


# Part One
def next_secret_number(x):
    x ^= x << 6
    x &= 0xFFFFFF
    x ^= x >> 5
    # x &= 0xFFFFFF redundant
    x ^= x << 11
    x &= 0xFFFFFF
    return x


def nth_secret_number(x, n):
    for _ in range(n):
        x = next_secret_number(x)
    return x


def part_1(input_file):
    data = load_data(input_file)
    return sum(nth_secret_number(x, 2000) for x in data)


# Part Two
def price_per_sequence(secret, n):
    price = secret % 10
    window = deque(maxlen=4)
    lookup = {}
    for _ in range(n):
        secret = next_secret_number(secret)
        new_price = secret % 10
        window.append(new_price - price)
        price = new_price
        if len(window) == 4:
            seq = tuple(window)
            if seq not in lookup:
                lookup[seq] = price
    return lookup


def part_2(input_file):
    data = load_data(input_file)
    total = defaultdict(int)
    for secret in data:
        lookup = price_per_sequence(secret, 2000)
        for seq, price in lookup.items():
            total[seq] += price
    return max(total.values())


if __name__ == "__main__":
    run(part_1, "data/day22-example1.txt", expected=37327623)
    run(part_1, "data/day22-data.txt", expected=16999668565)
    run(part_2, "data/day22-example2.txt", expected=23)
    run(part_2, "data/day22-data.txt", expected=1898)
