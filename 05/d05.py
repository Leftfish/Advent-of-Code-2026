import os

DAY = 5

def parse_data(data):
    return data.split(' ')

def run_instruction(raw_instruction, val):
    v = str(val)
    if 'bksp' in raw_instruction:
        return 0 if len(v) == 1 else int(v[:-1])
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
        return int(str(val) + str(int(raw_instruction[1:-1])))

def dfs_with_max_depth(instructions, max_depth):
    visited = set()
    start = (0, 0)
    visited.add(start)
    stack = [start]
    while stack:
        val, clicks = stack.pop()
        if clicks >= max_depth:
            continue
        for instruction in instructions:
            new_val = run_instruction(instruction, val)
            new_clicks = clicks + 1
            res = (new_val, new_clicks)
            if res not in visited:
                visited.add(res)
                stack.append(res)
    return sum(set([v for v, c in visited]))

def dfs_with_max_screen(instructions, max_screen):
    visited = set()
    start = 0
    visited.add(start)
    stack = [start]
    while stack:
        val = stack.pop()
        for instruction in instructions:
            new_val = run_instruction(instruction, val)
            if len(str(new_val)) > max_screen:
                continue
            if new_val not in visited:
                visited.add(new_val)
                stack.append(new_val)
    return sum(visited)

TEST_DATA = '''[9] [*9] [/2] [1->9] [oct] [bksp]'''
print(f'Day {DAY} of Advent of Code!')
print('Testing...')
print('Max three clicks:', dfs_with_max_depth(parse_data(TEST_DATA), 3) == 4268)
print('Max four digits:', dfs_with_max_screen(parse_data(TEST_DATA), 4) == 35332647)

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    print('Max three clicks:', dfs_with_max_depth(parse_data(data), 3))
    print('Max four digits:', dfs_with_max_screen(parse_data(data), 4))
