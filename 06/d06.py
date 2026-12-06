import os

from collections import defaultdict

DAY = 6

TEST_DATA = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''

def parse_data(data):
    grid = defaultdict(set)
    for line in data.splitlines():
        light, connections = line.split('-')
        connections = set([int(c) for c in connections.split(',')])
        for c in connections:
            grid[int(light)].add(c)
            grid[c].add(int(light))
    return grid

def find_middle(grid):
    while len(grid) > 1:
        to_remove = set()
        for light in grid:
            sz = len(grid[light])
            if sz < 4:
                to_remove.add(light)

        for edge_light in to_remove:
            neighbors = grid[edge_light]
            for neighbor in neighbors:
                if neighbor in grid:
                    grid[neighbor].remove(edge_light)
            grid.pop(edge_light)

    return list(grid.keys())[0]

grid = parse_data(TEST_DATA)
print(f'Day {DAY} of Advent of Code!')
print('Testing...')
print('Middle light ID:', find_middle(grid.copy()) == 6)

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    grid = parse_data(data)
    print('Middle light ID:', find_middle(grid.copy()))
