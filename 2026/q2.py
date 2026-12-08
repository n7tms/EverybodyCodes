# EverybodyCodes - Lord of the Wings - Quest 1

import os
import time
import re

QUEST = "2"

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

    groups = []
    for d in data:
        groups.append(d.split(" "))

    return groups


def manage_order(g: list, h: int, s: int):
    # if h exists, and s exists . . . is s before h? If not, remove h and insert h at index of s
    if h in g and s in g:
        if g.index(s) < g.index(h):
            g.remove(h)
            g.insert(g.index(s), h)

    # if h exists, and s not exists . . . insert s at index of h+1
    elif h in g and s not in g:
        g.insert(g.index(h)+1, s)

    # if h not exists and s exists . . . insert h at index of s
    elif h not in g and s in g:
        g.insert(g.index(s), h)

    # if h not exists and s not exists . . . append h; append s
    elif h not in g and s not in g:
        g.append(h)
        g.append(s)

    return g


def order_groups(order: list, d: list) -> int:
    for group in d:
        if group[1] == ">":     # [0] is harder than [2]
            order = manage_order(order, group[0], group[2])
        else:                   # [2] is harder than [0]
            order = manage_order(order, group[2], group[0])

    return order

def part1(data):     # => 350457
    checksum = 0

    # Sample data: 4<3 2<5 3>1 1>2 1<5 4<1 3>2 4<2 3>5 4<5

    for d in data:
        order = []
        order = order_groups([], d)
        order = order_groups(order, d)  # double check

        checksum += int(''.join(order))

    return checksum


def part2(data):     # => 57423502323
    checksum = 0

    # Sample data: 4<3 2<5 3>1 1>2 1<5 4<1 3>2 4<2 3>5 4<5

    for d in data:
        order = []
        order = order_groups([], d)
        order = order_groups(order, d)  # double check

        checksum += int(''.join(order))

    return checksum


def part3(data):     # => 588028682493
    checksum = 0

    # Sample data: 4<3 2<5 3>1 1>2 1<5 4<1 3>2 4<2 3>5 4<5

    for d in data:
        order = []
        order = order_groups([], d)
        order = order_groups(order, d)  # double check
        order = order_groups(order, d)  # triple check
        order = order_groups(order, d)  # quaddruple check
        order = order_groups(order, d)  # 5-x check

        checksum += int(''.join(order))

    return checksum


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


