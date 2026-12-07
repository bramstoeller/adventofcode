# Advent of Code 2024, Day 20
# https://adventofcode.com/2024/day/20


# Part One and Two
def load_map(file_name):
    lines = open(file_name, "r").read().split()
    grid = {x + y * 1j: c for y, row in enumerate(lines) for x, c in enumerate(row)}
    start = next(p for p, c in grid.items() if c == "S")
    end = next(p for p, c in grid.items() if c == "E")
    return grid, start, end


def find_track(grid, start, end):
    track = [start]
    visited = {start}
    while track[-1] != end:
        nbh = (track[-1] + d for d in [1, 1j, -1, -1j])
        nxt = [nb for nb in nbh if grid[nb] != "#" and nb not in visited]
        assert len(nxt) == 1
        track.append(nxt[0])
        visited.add(nxt[0])
    return track


def count_cheats(track, max_cheat, min_saving):
    n = 0
    for i, a in enumerate(track):
        for j in range(i + min_saving, len(track)):
            d = track[j] - a
            dist = abs(d.real) + abs(d.imag)
            if dist <= max_cheat and j - i - dist >= min_saving:
                n += 1
    return n


def part_1_and_2(file_name, max_cheat, min_saving):
    grid, start, end = load_map(file_name)
    track = find_track(grid, start, end)
    return count_cheats(track, max_cheat=max_cheat, min_saving=min_saving)


if __name__ == "__main__":
    from utils import run

    run(part_1_and_2, "data/day20-example.txt", max_cheat=2, min_saving=10, expected=10)
    run(part_1_and_2, "data/day20-data.txt", max_cheat=2, min_saving=100, expected=1375)
    run(part_1_and_2, "data/day20-example.txt", max_cheat=20, min_saving=60, expected=129)
    run(part_1_and_2, "data/day20-data.txt", max_cheat=20, min_saving=100, expected=983054)
