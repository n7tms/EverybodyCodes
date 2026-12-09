# EverybodyCodes - Lord of the Wings - Quest 3

import os
import time
import re
from itertools import cycle

QUEST = "3"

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

    votes = []
    for d in data:

# ISO-6 51
        standard,vote = d[4:].split(" ")
        votes.append([standard, vote])

    return votes


def calc_vote(s: str, n: str) -> int:
    # return (int(n[0]) * int(s[0])**3) + (int(n[1]) * int(s[1])**2) + (int(n[2]) * int(s[2])**1) + (int(n[3]) * int(s[3])**0)    

    total = 0
    # for convenience, reverse both the strings (then the power lines up with the digit's place)
    sr = s[::-1]
    nr = n[::-1]
    for p in range(0,len(sr)):
        t = int(nr[p]) * int(sr[p])**p
        total += t

    return total



def part1(data):     # => 16075
    final_votes = 0
    for s,n in data:
        vote = calc_vote(s,n)
        final_votes += vote

    return final_votes


def part2(data):     # => 19373823709
    final_votes = 0
    for s,n in data:
        # first normalize the standard
        rpt_s = cycle(s[::-1])
        while len(s) < len(n):
            s = next(rpt_s) + s

        if len(n) < len(s):
            n = ("0"*(len(s)-len(n))) + n
        vote = calc_vote(s, n)
        final_votes += vote

    return final_votes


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


