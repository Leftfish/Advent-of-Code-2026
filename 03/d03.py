import os
from collections import defaultdict

DAY = 3

TEST_DATA = '''#.#.#
.....
#.#.#
.....
#.#.#'''

WALL = '#'

def parse_data(data):
    row_map = defaultdict(dict)
    col_map = defaultdict(dict)
    grid = defaultdict(int)
    for i, row in enumerate(data.splitlines()):
        for j, fld in enumerate(row):
            if fld == WALL:
                row_map[i][j] = WALL
                col_map[j][i] = WALL
                grid[(i, j)] = WALL
    return row_map, col_map, grid

def count_sq(row_map, col_map, grid):
    s = 0
    for col in sorted(col_map):
        for row in row_map[col]:
            corners = [c for c in row_map[col] if c > row]
            for corner in corners:
                edge_len = corner - row
                bot_left = (col + edge_len, row)
                bot_right = (col + edge_len, corner)
                if bot_left in grid and bot_right in grid:
                    s += 1
    return s


print(f'Day {DAY} of Advent of Code!')
print('Testing...')
row_map, col_map, grid = parse_data(TEST_DATA)
print(count_sq(row_map, col_map, grid))

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    row_map, col_map, grid = parse_data(data)
    print(count_sq(row_map, col_map, grid))

