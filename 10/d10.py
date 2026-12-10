import os

from collections import deque
from math import prod

DAY = 10

TEST_DATA = '''###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################'''

ROBOT, END, SPACE, WALL = '@', 'S', '.', '#'

def parse_data(data):
    grid = set()
    robots = []
    stops = []
    for i, line in enumerate(data.splitlines()):
        for j, c in enumerate(line):
            if c is not WALL:
                grid.add((i, j))
            if c == ROBOT:
                robots.append((i, j))
            elif c == END:
                stops.append((i, j))

    return grid, robots, stops

grid, robots, stops = parse_data(TEST_DATA)

UP, RIGHT, DOWN, LEFT = ((-1, 0), (0, 1), (1, 0), (0, -1))

DIRECTIONS = [UP, RIGHT, DOWN, LEFT]

def bfs(grid, start, stops):
    Q = deque([(start, 0)])
    visited = set([start])
    while Q:
        current, steps = Q.popleft()
        if current != start and current in stops:
            return steps
        else:
            neighbors = []
            for direction in DIRECTIONS:
                new = (current[0] + direction[0], current[1] + direction[1])
                if new in grid:
                    neighbors.append(new)
            for neighbor in neighbors:
                if neighbor not in visited:
                    visited.add(neighbor)
                    new = (neighbor, steps + 1)
                    Q.append(new)

data = TEST_DATA



results = [bfs(grid, r, stops) for r in robots]
areas = data.split('\n\n')
robots = [area.count(ROBOT) for area in areas]




print(f'Day {DAY} of Advent of Code!')
print('Testing...')

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    grid, robots, stops = parse_data(data)
    results = [bfs(grid, r, stops) for r in robots]
    areas = data.split('\n\n')
    robots = [area.count(ROBOT) for area in areas]

    print(results, robots)
    print(sum([12, 16, 12, 24]) * sum([8, 8, 8, 8, 8, 8, 12, 8, 8, 8, 8, 8]) * sum([16, 12, 20, 12, 12]) * sum([44, 28, 32]) * sum([288, 360]))