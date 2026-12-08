# Advent of Code 2024, Day 23
# https://adventofcode.com/2024/day/23
from collections import defaultdict

from utils import run


def load_data(input_file: str):
    connection_map = defaultdict(set)
    for line in open(input_file).read().strip().split("\n"):
        a, b = line.split("-")
        connection_map[a].add(b)
        connection_map[b].add(a)
    return connection_map


# Part One
def part_1(input_file):
    connection_map = load_data(input_file)
    groups = set()
    for a, b_list in connection_map.items():
        for b in b_list:
            for c in connection_map.get(b, {}):
                if a not in connection_map.get(c, {}):
                    continue
                group = {a, b, c}
                if any(x[0] == "t" for x in group):
                    groups.add(tuple(sorted(group)))
    return len(groups)


# Part Two
def largest_cluster(nodes, connections, candidates):
    if not candidates:
        return nodes
    largest = {}
    for n in candidates:
        c = largest_cluster(nodes | {n}, connections, {c for c in candidates & connections[n] if c > n})
        if len(c) > len(largest):
            largest = c
    return largest


def part_2(input_file):
    connection_map = load_data(input_file)
    cluster = largest_cluster(set(), connection_map, set(connection_map))
    return ",".join(sorted(cluster))


if __name__ == "__main__":
    run(part_1, "data/day23-example.txt", expected=7)
    run(part_1, "data/day23-data.txt", expected=1485)
    run(part_2, "data/day23-example.txt", expected="co,de,ka,ta")
    run(part_2, "data/day23-data.txt", expected="cc,dz,ea,hj,if,it,kf,qo,sk,ug,ut,uv,wh")
