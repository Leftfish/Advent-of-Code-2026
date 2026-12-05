import os

from collections import defaultdict

DAY = 5

TEST_DATA = '''[9] [*9] [/2] [1->9] [oct] [bksp]'''


def run_instruction(raw_instruction, val):
    v = str(val)
    if 'bksp' in raw_instruction:
        if len(v) == 1:
            return 0
        else:
            return int(v[:-1])
    elif 'oct' in raw_instruction:
        return int(oct(val)[2:])
    elif '->' in raw_instruction:
        cur, new = raw_instruction[1:-1].split('->')
        return int(v.replace(str(cur), str(new)))
    elif '/' in raw_instruction:
        divisor = int(raw_instruction[2:-1])
        return val // divisor   
    elif '*' in raw_instruction:
        multiplier = int(raw_instruction[2:-1])
        return val * multiplier
    else:
        new = int(raw_instruction[1:-1])
        return int(str(val) + str(new))

def parse_data(data):
    return data.split(' ')

def dfs(instructions, max_depth):
    visited = set()
    start = (0, 0)
    visited.add(start)
    stack = [start]
    while stack:
        val, clicks = stack.pop()
        if clicks > max_depth:
            continue
        print(f'Checking for val = {val} at {clicks} clicks')
        for instruction in instructions:
            new_val = run_instruction(instruction, val)
            new_clicks = clicks + 1
            res = (new_val, new_clicks)
            if res not in visited:
                visited.add(res)
                stack.append(res)

    print(sum(set([v for v, c in visited if c <= max_depth])))

print(f'Day {DAY} of Advent of Code!')
print('Testing...')
dfs(parse_data(TEST_DATA), 3)

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    dfs(parse_data(data), 3)