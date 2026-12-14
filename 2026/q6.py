# EverybodyCodes - Lord of the Wings - Quest 6

import os
import time
import re

QUEST = "6"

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

    recipe = dict()
    for d in data:
        it, ingr_tmp = d.split(":")
        ingrs = ingr_tmp.split(",")
        recipe[it] = ingrs
    return recipe



def part1(data):     # => 42
    ingrs = set()
    # ingrs.add("NULL")
    to_be_checked = set()

    for x in data["NULL"]:
        to_be_checked.add(x)

    while to_be_checked:
        ing = to_be_checked.pop()
        if ing not in ingrs:
            ingrs.add(ing)
            if ing in data:
                for x in data[ing]:
                    if x not in ingrs:
                        to_be_checked.add(x)
    ingrs.discard("NULL")
    total_ingrs = len(ingrs)
    return total_ingrs


def part2(data):     # => 809
    ingrs = set()
    # ingrs.add("NULL")
    to_be_checked = set()

    for x in data.items():
        if "NULL" in x[1]:
            to_be_checked.add(x[0])

    while to_be_checked:
        ing = to_be_checked.pop()
        if ing not in ingrs:
            ingrs.add(ing)
            for x in data.items():
                if ing in x[1] and x[0] not in ingrs:
                    # ingrs.add(x[0])
                    to_be_checked.add(x[0])

    ingrs.discard("NULL")
    total_ingrs = len(ingrs)
    return total_ingrs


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


