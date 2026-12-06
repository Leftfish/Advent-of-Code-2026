import os

from collections import defaultdict, deque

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
    return square

grid = parse_data(TEST_DATA)
square = build_square(grid)

expected_delta = {(1,2): (-1,2), 
                  (2,3): (2,-2),
                  (1,3): (1,0)}

coords = {}
for coord, id in square.items():
    if id in (1,2,3):
        coords[id] = coord

for pair, delta in expected_delta.items():
    this, other = pair
    di = coords[other][0] - coords[this][0]
    dj = coords[other][1] - coords[this][1]
    print(this, other, di, dj, delta)
    
    

#1-2:-1,2
#2-3 2,-2
#1-3 1,0


print(f'Day {DAY} of Advent of Code!')
print('Testing...')
print('Middle light ID:', find_middle(grid.copy()) == 6)

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    grid = parse_data(data)
    print('Middle light ID:', find_middle(grid.copy()))
    middle = 246
grid = parse_data(data)
corners = [c for c in grid if len(grid[c]) == 2]
size = int(len(grid)**0.5)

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

coords = {}
for coord, id in square.items():
    if id in (1,2,3):
        coords[id] = coord
print(coords)