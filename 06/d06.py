import os

from collections import defaultdict, deque
import numpy as np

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

def bfs(grid, start, stop):
    Q = deque([(start, [start])])
    visited = set([start])
    while Q:
        current, path = Q.popleft()
        if current is not start and current in stop:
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
    square = {}
    wall = bfs(grid, corners[1], corners)
    i = 0
    for j, id in enumerate(wall):
        square[(i, j)] = id

    for i in range(1, size):
        for j, v in enumerate(wall[-size:]):
            id = [n for n in grid[v] if n not in wall].pop()
            square[(i, j)] = id
            wall.append(id)
    return square, wall

def check_deltas(wall, expected_delta):
    coords = {}
    for i, row in enumerate(wall):
        for j, id in enumerate(row):
            if id in (1,2,3):
                coords[id] = (i, j)
    for pair, delta in expected_delta.items():
        this, other = pair
        di = coords[other][0] - coords[this][0]
        dj = coords[other][1] - coords[this][1]
        if not (delta[0] == di and delta[1] == dj):
            return False
    return True

def find_alignment(wall, expected_delta):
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

grid = parse_data(TEST_DATA)
square, wall = build_square(grid)
wall = np.array(wall).reshape(3,3)

expected_delta = {(1,2): (-1,2), 
                  (2,3): (2,-2),
                  (1,3): (1,0)}

expected_coords = {1: (11, 20),
                   2: (10, 22),
                   3: (12, 20)}

wall = find_alignment(wall, expected_delta)
searched = 7
offset, raw_coords = (0, 0), (0, 0)
for i, row in enumerate(wall):
        for j, id in enumerate(row):
            if id in (1,2,3):
                offset = (expected_coords[id][0] - i, expected_coords[id][1] - j)
            elif id == searched:
                raw_coords = (i, j)

print(f'{raw_coords[0] + offset[0]},{raw_coords[1] + offset[1]}')


print(f'Day {DAY} of Advent of Code!')
print('Testing...')
print('Middle light ID:', find_middle(grid.copy()) == 6)

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    print('Middle light ID:', find_middle(parse_data(data)))
square, wall = build_square(parse_data(data))
wall = np.array(wall).reshape(41,41)
expected_delta = {(1,2): (-18,29),
                  (2,3): (27,-24),
                  (1,3): (9,5)}

expected_coords = {1: (47, 30),
                   2: (29, 59),
                   3: (56, 35)}

wall = find_alignment(wall, expected_delta)
searched = 2026
offset, raw_coords = (0, 0), (0, 0)
for i, row in enumerate(wall):
        for j, id in enumerate(row):
            if id in (1,2,3):
                offset = (expected_coords[id][0] - i, expected_coords[id][1] - j)
            elif id == searched:
                raw_coords = (i, j)

print(f'{raw_coords[0] + offset[0]},{raw_coords[1] + offset[1]}')