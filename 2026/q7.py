# EverybodyCodes - Lord of the Wings - Quest 7

import os
import time
import re
from collections import deque

QUEST = "7"

# IN_FILE2 = os.path.join("2026","inputs",f"2026.{QUEST}-01.sample.txt")
IN_FILE1 = os.path.join("2026","inputs",f"2026.{QUEST}-01.txt")
IN_FILE2 = os.path.join("2026","inputs",f"2026.{QUEST}-02.txt")
IN_FILE3 = os.path.join("2026","inputs",f"2026.{QUEST}-03.txt")


def parse_mine(IN_FILE):
    """
    Parse
    """
    with open(IN_FILE) as fp:
        data = fp.read().strip().split("\n")

    pattern = re.compile(r"id=(?P<id>\d+),\s*energy=(?P<energy>\d+),\s*connections=(?P<connections>\d+(?:,\d+)*)")
    clouds = list()

    for line in data:
        m = pattern.search(line)
        if m is None:
            continue
        clouds.append([
            int(m["id"]),
            int(m["energy"]),
            [int(x) for x in m["connections"].split(",")],
        ])

    return clouds


def part1_mine(clouds):     # => 
    total_energy = dict()

    # find the cloud with the most connections
    max_connection_id = -1
    max_connections = 0
    for cloud, _, connections in clouds:
        if len(connections) > max_connections:
            max_connection_id = cloud
            max_connections = len(connections)


    cloud, energy, connections = clouds[max_connection_id-1]
    if cloud in total_energy:
        total_energy[cloud] += energy
    else:
        total_energy[cloud] = energy + energy

    if energy > 1:
        energy -= 1

        impulses = [c for c in connections]
        while energy > 0 and impulses:
            next_impulses = list()
            for i in impulses:
                if i in total_energy:
                    total_energy[i] += energy
                else:
                    total_energy[i] = energy + clouds[i-1][1]
                for j in clouds[i-1][2]:
                    next_impulses.append(j)
            impulses = next_impulses.copy()
            energy -= 1

    # check for any clouds that haven't been "energized" yet.
    for cloud, energy, _ in clouds:
        if cloud not in total_energy:
            total_energy[cloud] = energy

    the_sum = sum(total_energy.values())
    return the_sum


def parse(IN_FILE):
    with open(IN_FILE) as fp:
        data = fp.read().strip().split("\n")

    return data
    

def part1(clouds):      # => 282
    ENERGY = {}
    E = {}

    for line in clouds:
        id_, energy, connections = line.split()
        id_ = int(id_.removeprefix('id=').removesuffix(','))
        energy = int(energy.removeprefix('energy=').removesuffix(','))
        connections = [int(x) for x in connections.removeprefix('connections=').split(',')]
        ENERGY[id_] = energy
        E[id_] = connections


    start = None
    for v in E:
        if start is None or len(E[v]) > len(E[start]):
            start = v

    Q = deque([(start,5)])
    while Q:
        x,amt = Q.popleft()
        ENERGY[x] += amt
        if amt > 1:
            for v in E[x]:
                Q.append((v,amt-1))

    return sum(ENERGY.values())
      



def part2(clouds):     # => 115447204
    ENERGY = {}
    E = {}

    for line in clouds:
        id_, energy, connections = line.split()
        id_ = int(id_.removeprefix('id=').removesuffix(','))
        energy = int(energy.removeprefix('energy=').removesuffix(','))
        connections = [int(x) for x in connections.removeprefix('connections=').split(',')]
        ENERGY[id_] = energy
        E[id_] = connections


    start = None
    for v in E:
        if start is None or len(E[v]) > len(E[start]):
            start = v

    Q = deque([(start,10)])
    while Q:
        x,amt = Q.popleft()
        ENERGY[x] += amt
        if amt > 1:
            for v in E[x]:
                Q.append((v,amt-1))

    return sum(ENERGY.values())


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


