import os

DAY = 9

UP, RIGHT, DOWN, LEFT = [(-1, 0), (0, 1), (1, 0), (0, -1)]
DIRECTIONS = [UP, RIGHT, DOWN, LEFT]

PIPES = {
    'F': {RIGHT, DOWN},
    '|': {UP, DOWN},
    'L': {UP, RIGHT},
    'J': {UP, LEFT},
    '7': {DOWN, LEFT},
    '-': {LEFT, RIGHT},
}

PRICES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13    
}

RECIPROCALS = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}

def parse_grid(data):
    grid = {}
    for i, row in enumerate(data.splitlines()):
        for j, c in enumerate(row):
            if c != '#':
                grid[(i, j)] = c
    return grid


def is_valid(point, direction, grid, pipe):
    adj = (point[0] + direction[0], point[1] + direction[1])
    ngbhr = grid.get(adj)
    can_connect = direction in PIPES[pipe]
    
    if ngbhr == '.':
        return True

    if ngbhr is None:
        return False if can_connect else True
    
    must_connect = RECIPROCALS[direction] in PIPES[ngbhr]

    return can_connect == must_connect

def deduce_missing_pipes(grid):
    while True:
        new_grid = {k: v for k, v in grid.items()}
        inc = 0
        for point in grid:
            if grid[point] == '.':
                candidates = []
                i, j = point
                for pipe in PIPES:
                    check = [is_valid(point, direction, grid, pipe) for direction in DIRECTIONS]
                    if all(check):
                        candidates.append(pipe)
                if len(candidates) == 1:
                    new_grid[point] = candidates.pop()
                    inc += 1

        if inc > 0:
            grid = new_grid
        else:
            return grid


# Idea for part 2: backtracking?


TEST_DATA = '''...#..
......
F...F.
L..7..
......
...#..'''

print(f'Day {DAY} of Advent of Code!')
print('Testing...')
grid = deduce_missing_pipes(parse_grid(TEST_DATA))
print('After deducing:', sum(PRICES[value] * (1 + point[0] + 1000 * point[1]) for point, value in grid.items() if value != '.') == 290521)

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    grid = deduce_missing_pipes(parse_grid(data))
    print('After deducing:', sum(PRICES[value] * (1 + point[0] + 1000 * point[1]) for point, value in grid.items() if value != '.'))
