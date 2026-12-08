# EverybodyCodes - Lord of the Wings - Quest 1

import os
import time
import re


QUEST = "1"

# IN_FILE2 = os.path.join("2026","inputs",f"2026.{QUEST}-01.sample.txt")
IN_FILE1 = os.path.join("2026","inputs",f"2026.{QUEST}-01.txt")
IN_FILE2 = os.path.join("2026","inputs",f"2026.{QUEST}-02.txt")
IN_FILE3 = os.path.join("2026","inputs",f"2026.{QUEST}-03.txt")


def parse(IN_FILE):
    """
    Parse
    """
    with open(IN_FILE) as fp:
        data = fp.read().strip().split(",")

    data = [int(x) for x in data]
    return data



def part1(data):     # => 1452
    pine_cones_needed = 0

    for d in data:
        for x in range(1,1000):
            if x*x < d: continue
            pine_cones_needed += (x*x) - d
            break

    return pine_cones_needed


def part2(data):     # => 307
    pine_cones_needed = 0

    for d in data:
        for x in range(3,100000):
            complete = (x*x) - ((x-2)*(x-2))
            if complete < d: continue
            pine_cones_needed += complete - d
            break

    return pine_cones_needed
    

def part3(data):     # => 682048
    pine_cones_needed = 0

    for d in data:
        for x in range(3,10000000,2):
            complete = (x*x) - 1
            if complete < d: continue
            pine_cones_needed += complete - d
            break

    return pine_cones_needed


def solve():
    """Solve the puzzle for the given input."""
    x = parse(IN_FILE1)
    start_time = time.time()
    p1 = str(part1(x))
    exec_time = time.time() - start_time
    print(f"part 1: {p1} ({exec_time:.4f} sec)")

    x = parse(IN_FILE2)
    start_time = time.time()
    p2 = str(part2(x))
    exec_time = time.time() - start_time
    print(f"part 2: {p2} ({exec_time:.4f} sec)")

    x = parse(IN_FILE3)
    start_time = time.time()
    p3 = str(part3(x))
    exec_time = time.time() - start_time
    print(f"part 3: {p3} ({exec_time:.4f} sec)")


if __name__ == "__main__":
    solve()


