import os

DAY = 2

PATTERN = {p: l for l, p in enumerate('roygbv')}

def move(pattern, instructions):
    distance = 0
    cur = 0
    for c in instructions:
        nxt = pattern[c]
        distance += 6 - (cur - nxt) % 6
        cur = nxt
    return distance

def rearrange(pattern, instructions):
    modified_pattern = pattern.copy()
    modified_pattern['r'] = 6
    s = ''.join(sorted(instructions, key = lambda i: modified_pattern[i], reverse=True))
    return s

print('Simple program:', move(PATTERN, 'roygbv') == 11)
print('Long program:', move(PATTERN, rearrange(PATTERN, 'roygbvroygbvroygbv')) == 103)

print(f'Day {DAY} of Advent of Code!')
print('Testing...')

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    print('Simple program:', move(PATTERN, data))
    print('Long program:', move(PATTERN, rearrange(PATTERN, data)))
