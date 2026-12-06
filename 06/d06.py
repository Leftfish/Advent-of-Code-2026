import os

from collections import defaultdict, deque
import numpy as np

DAY = 6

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

def bfs(grid, start, stop):
    Q = deque([(start, [start])])
    visited = set([start])
    while Q:
        current, path = Q.popleft()
        if current != start and current in stop:
            return path
        else:
            for neighbor in grid[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    new = (neighbor, path + [neighbor])
                    Q.append(new)

def build_square(grid):
    size = int(len(grid)**0.5)
    corners = [c for c in grid if len(grid[c]) == 2]
    wall = bfs(grid, corners[1], corners)

    for i in range(1, size):
        for j, v in enumerate(wall[-size:]):
            light = [n for n in grid[v] if n not in wall].pop()
            wall.append(light)
    return wall

def check_deltas(wall, expected_delta):
    coords = {}
    for i, row in enumerate(wall):
        for j, light in enumerate(row):
            if light in (1,2,3):
                coords[light] = (i, j)
    for pair, delta in expected_delta.items():
        this, other = pair
        di = coords[other][0] - coords[this][0]
        dj = coords[other][1] - coords[this][1]
        if not (delta[0] == di and delta[1] == dj):
            return False
    return True

exp_coord = {1: (11, 20),
            2: (10, 22),
            3: (12, 20)}

def find_alignment(wall, exp_coord):
    expected_delta = {(1,2): (exp_coord[2][0]-exp_coord[1][0], exp_coord[2][1]-exp_coord[1][1]),
                    (2,3): (exp_coord[3][0]-exp_coord[2][0], exp_coord[3][1]-exp_coord[2][1]),
                    (1,3): (exp_coord[3][0]-exp_coord[1][0], exp_coord[3][1]-exp_coord[1][1])}
    for i in range(4):
        wall = np.rot90(wall, i)
        res = check_deltas(wall, expected_delta)
        if res:
            return wall
    wall = np.flipud(wall)
    for i in range(4):
        wall = np.rot90(wall, i)
        res = check_deltas(wall, expected_delta)
        if res:
            return wall

def find_light_after_alignment(aligned_wall, searched, exp_coord):
    offset, raw_coords = (0, 0), (0, 0)
    for i, row in enumerate(aligned_wall):
        for j, light in enumerate(row):
            if light in (1,2,3):
                offset = (exp_coord[light][0] - i, exp_coord[light][1] - j)
            elif light == searched:
                raw_coords = (i, j)
    return f'{raw_coords[0] + offset[0]},{raw_coords[1] + offset[1]}'


TEST_DATA = '''7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3'''

print(f'Day {DAY} of Advent of Code!')
print('Testing...')
grid = parse_data(TEST_DATA)
size = int(len(grid)**0.5)
wall = np.array(build_square(grid)).reshape(size, size)

exp_coord = {1: (11, 20),
            2: (10, 22),
            3: (12, 20)}

wall = find_alignment(wall, exp_coord)

print('Middle light ID:', find_middle(grid.copy()) == 6)
print('Light 7 after allignment:', find_light_after_alignment(wall, 7, exp_coord) == '12,22')

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    grid = parse_data(data)
    size = int(len(grid)**0.5)
    wall = np.array(build_square(grid)).reshape(size, size)

    exp_coord = {1: (47, 30),
                    2: (29, 59),
                    3: (56, 35)}

    wall = find_alignment(wall, exp_coord)

    print('Middle light ID:', find_middle(parse_data(data)))
    print('Light 2026 after allignment:', find_light_after_alignment(wall, 2026, exp_coord))
