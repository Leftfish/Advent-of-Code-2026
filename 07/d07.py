import os

import re
import numpy as np

DAY = 7

def make_coords(data):
    coords = {}
    for line in data.splitlines():
        point, place = line.split(' is ')
        coords[point] = place
    return coords

def where_is(place, coords):
    point = coords[place]
    if 'at' in point:
        i, j = re.findall(r'(\d+),(\d+)', point)[0]
        return (int(i), int(j))
    elif 'from' in point:
        p1, p2, ref = re.findall(r'([+-]\d+),([+-]\d+) from (\w+)', point)[0]
        c_ref = where_is(ref, coords)
        i = c_ref[0] + int(p1)
        j = c_ref[1] + int(p2)
        return (i, j)
    elif 'between' in point:
        p1, p2 = re.findall(r'(\w+) and (\w+)', point)[0]
        ref_1 = where_is(p1, coords)
        ref_2 = where_is(p2, coords)
        i = (ref_1[0] + ref_2[0]) / 2
        j = (ref_1[1] + ref_2[1]) / 2
        return (int(i), int(j))

# Part 2 conceptually based on: https://www.reddit.com/r/adventofcode/comments/1yeuk5m/comment/19tr04e2qgghs/
# Understanding that this is essentially a system of linear equations was not the hard part.
# The hard part was turning this into code, and this is why I had to see someone else applying np.linalg
# I also needed some LLM help to understand the way the instructions are turned into matrices for np.linalg

def parse_for_linalg(data):
    equations = []
    node_names = []
    for point in data.splitlines():
        node_name = re.findall(r'(\w+) is', point)[0]

        # 'is at' means that A = (i, j)
        if 'is at' in point:
            i, j = re.findall(r'(\d+),(\d+)', point)[0]
            parsed = ({node_name: 1}, (int(i), int(j))) # tuple {name: coeff}, (i, j)

        # 'is X from' means that A = B + (i, j) so A - B = (i, j)
        elif 'from' in point:
            p1, p2, ref = re.findall(r'([+-]\d+),([+-]\d+) from (\w+)', point)[0]
            parsed = ({node_name: 1, ref: -1}, (int(p1), int(p2)))

        # 'is between' means that (A + B) / 2 = C so 2C - A - B = (0, 0)
        elif 'is between' in point:
            p1, p2 = re.findall(r'(\w+) and (\w+)', point)[0]
            parsed = ({node_name: 2, p1: -1, p2: -1}, (0, 0))

        equations.append(parsed)
        node_names.extend(parsed[0])

    return equations, list(dict.fromkeys(node_names))

def solve_with_linalg(data):
    equations, node_names = parse_for_linalg(data)
    # left-hand side - these are the coefficients
    lhs = [[coeffs.get(node, 0) for node in node_names] for coeffs, rhs in equations]
    # right-hand side - these are the coordinates
    rhs = [rhs for coeffs, rhs in equations]
    # linear algebra magic: solve AX = B
    solution = np.linalg.lstsq(lhs, rhs)[0].round()
    # now find the row where 'X' is stored
    i, j = solution[node_names.index('X')]
    return (int(i), int(j))


TEST_DATA = '''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
X is between Y and Z
Y is at 0,0
Z is at 10,10
'''

print(f'Day {DAY} of Advent of Code!')
print('Testing...')
print('SHOVEL:', where_is('SHOVEL', make_coords(TEST_DATA)) == (10185, 13797))

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    print('SHOVEL:', where_is('SHOVEL', make_coords(data)))
    print('X:', solve_with_linalg(data))
