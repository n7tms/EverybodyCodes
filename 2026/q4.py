# EverybodyCodes - Lord of the Wings - Quest 4

import os
import time
import re

QUEST = "4"

# IN_FILE2 = os.path.join("2026","inputs",f"2026.{QUEST}-01.sample.txt")
IN_FILE1 = os.path.join("2026","inputs",f"2026.{QUEST}-01.txt")
IN_FILE2 = os.path.join("2026","inputs",f"2026.{QUEST}-02.txt")
IN_FILE3 = os.path.join("2026","inputs",f"2026.{QUEST}-03.txt")


def parse(IN_FILE):
    """
    Parse
    """
    with open(IN_FILE) as fp:
        data = fp.read().strip().split("\n")

    participants = []
    for line in data:
        p = re.fullmatch(r"id=(\d+) quest=(\d+) part=(\d+) time=(\d+)", line)
        if p:
            id, quest, part, time = map(int, p.groups())
            participants.append([id, quest, part, time])

    return participants


def part1(data):     # => 195401
    total_time = dict()
    for id, _, _, ti in data:
        if id in total_time:
            total_time[id] += ti
        else:
            total_time[id] = ti

    times = []
    for ti in total_time.items():
        times.append(ti[1])

    checksum = 0
    times.sort()

    for i, t in enumerate(times, start=1):
        checksum += (i * t)

    return checksum


def part2(data):     # => 624964479
    total_time = dict()
    for id, qu, pa, ti in data:
        if id in total_time:
            total_time[id]["time"] += ti
            total_time[id]["parts"] += 1
        else:
            total_time[id] = {"parts": 1, "time": ti}

    times = []
    for ti in total_time.items():
        times.append([ti[1]["parts"], ti[1]["time"]])

    checksum = 0
    sorted_times = sorted(times, key=lambda x: (-x[0], x[1]))

    for i, t in enumerate(sorted_times, start=1):
        checksum += (i * t[1])

    return checksum


def part3(data):     # => 


    return 0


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

    # x = parse(IN_FILE3)
    # start_time = time.time()
    # p3 = str(part3(x))
    # exec_time = time.time() - start_time
    # print(f"part 3: {p3} ({exec_time:.4f} sec)")


if __name__ == "__main__":
    solve()


