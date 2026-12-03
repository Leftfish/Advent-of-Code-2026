import os
from collections import defaultdict

DAY = 3

WALL = '#'

### MY GOD THERE MUST HAVE BEEN A MORE EFFICIENT WAY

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

def count_normal_squares(row_map, col_map):
    s = 0
    for col in sorted(col_map):
        for row in row_map[col]:
            for corner in [c for c in row_map[col] if c > row]:
                edge_len = corner - row
                if row in row_map[col + edge_len] and corner in row_map[col + edge_len]:
                    s += 1
    return s

def count_all_squares(row_map, col_map, grid):
    s = 0
    visited = set()
    for col in sorted(row_map):
        for row in row_map[col]:
            top_left = (col, row)
            corners = []
            for candidate in [(c, col_map[c].keys()) for c in row_map.keys() if c > row]:
                can_r, can_cs = candidate
                for can_c in can_cs:
                    corners.append((can_c, can_r))
            for top_right in sorted(corners):
                dx = top_right[0] - top_left[0]
                dy = top_right[1] - top_left[1]
                bot_left = (top_left[0] + dy, top_left[1] - dx)
                bot_right = (top_right[0] + dy, top_right[1] - dx)
                square = frozenset([top_left, top_right, bot_left, bot_right])
                if square not in visited and bot_left in grid and bot_right in grid:
                    visited.add(square)
                    s += 1
    return s

TEST_DATA = '''#..#..#
.......
.......
#..#..#
.......
.......
#..#..#'''

print(f'Day {DAY} of Advent of Code!')
print('Testing...')
print('Normal squares:', count_normal_squares(*parse_data(TEST_DATA)[:2]) == 5)
print('All squares:', count_all_squares(*parse_data(TEST_DATA)) == 6)

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    print('Normal squares:', count_normal_squares(*parse_data(data)[:2]))
    print('All squares:', count_all_squares(*parse_data(data)))