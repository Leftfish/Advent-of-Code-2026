import os

import re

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
        i = (ref_1[0] + ref_2[0]) // 2
        j = (ref_1[1] + ref_2[1]) // 2
        return (i, j)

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
coords = make_coords(TEST_DATA)
print('SHOVEL:', where_is('SHOVEL', coords) == (10185, 13797))

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    coords = make_coords(data)
    print('SHOVEL:', where_is('SHOVEL', coords))
