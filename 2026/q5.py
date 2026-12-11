# EverybodyCodes - Lord of the Wings - Quest 5

import os
import time
import re

QUEST = "5"

# IN_FILE2 = os.path.join("2026","inputs",f"2026.{QUEST}-01.sample.txt")
IN_FILE1 = os.path.join("2026","inputs",f"2026.{QUEST}-01.txt")
IN_FILE2 = os.path.join("2026","inputs",f"2026.{QUEST}-02.txt")
IN_FILE3 = os.path.join("2026","inputs",f"2026.{QUEST}-03.txt")


def parse(IN_FILE):
    """
    Parse
    """
    with open(IN_FILE) as fp:
        # data = fp.read().strip().split("\n")
        map = [[int(c) for c in line.strip()] for line in fp if line.strip()]

    return map


def count_surroundings(m: list, py: int, px: int) -> int:
    rows, cols = len(m), len(m[0])
    count = 0

    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            r, c = py + dr, px + dc
            if 0 <= r < rows and 0 <= c < cols and m[r][c] >= 1:
                count += 1
    return count


def spread(grid):
    land_cells = 0

    rows, cols = len(grid), len(grid[0])
    cr, cc = rows // 2, cols // 2
    grid[cr][cc] = 2

    order = sorted(
        ((r,c) for r in range(rows) for c in range(cols)),
        key=lambda rc: (max(abs(rc[0] -cr), abs(rc[1] - cc)), rc[0], rc[1])
    )

    def neighbor_counts(r, c):
        nonzero = twos = 0
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    if grid[nr][nc] >= 1:
                        nonzero += 1
                    if grid[nr][nc] == 2:
                        twos += 1
        return nonzero, twos    

    changed = True
    while changed:
        changed = False
        for r,c in order:
            if grid[r][c] == 2:
                continue
            nonzero, twos = neighbor_counts(r,c)
            if twos > 0 and nonzero >= 5:
                grid[r][c] = 2
                changed = True


    return 0

def part1(data):     # => 1085
    spread(data)
    total_land = 0
    for row in data:
        # print("".join(str(v) for v in row))
        for col in row:
            if col == 2: total_land += 1

    return total_land


def part2(data):     # => 


    return 0


def part3(data):     # => 


    return 0


def solve():
    """Solve the puzzle for the given input."""
    x = parse(IN_FILE1)
    start_time = time.time()
    p1 = str(part1(x))
    exec_time = time.time() - start_time
    print(f"part 1: {p1} ({exec_time:.4f} sec)")

    # x = parse(IN_FILE2)
    # start_time = time.time()
    # p2 = str(part2(x))
    # exec_time = time.time() - start_time
    # print(f"part 2: {p2} ({exec_time:.4f} sec)")

    # x = parse(IN_FILE3)
    # start_time = time.time()
    # p3 = str(part3(x))
    # exec_time = time.time() - start_time
    # print(f"part 3: {p3} ({exec_time:.4f} sec)")


if __name__ == "__main__":
    solve()


