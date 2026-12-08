import os

from math import isqrt

DAY = 8

def parse_data(data):
    lines = [l.split(': ')[1] for l in data.splitlines()]
    seed, start, pass_length = lines[0], int(lines[1]), int(lines[2])
    return seed, start, pass_length

def build_string(seed, start, pass_length):
    i = 0
    s = seed
    while len(s) < start + pass_length:
        s = s + s[i-1:1+(i-1)*2][::-1]
        i += 1
    return s

def solve_naive(s):
    return s[start-1:start-1+pass_length]

def solve_with_math(s, seed, start, pass_length):
    # In each step n letters are added, where is a subsequent integer.
    # Since the total number of letters added is a triangular number, we use
    # a formula to reverse-engineer which triangular number a given index in a string belongs to
    get_n = lambda i, seed_len: (1 + isqrt(8 * (i - seed_len) + 1)) // 2

    # Each of those letters is at position k in a group of characters belonging
    # to this triangular number group n
    get_k = lambda i, n, seed_len: i - seed_len - n * (n - 1) / 2

    # And the previous place the character was taken from is j. We need to take into account the reversal.
    get_j = lambda n, k: int(2 * n - 2 - k)
    
    idxs = list(range(start-1,start+pass_length-1))
    
    passwd = ''

    # seed_len is used to offset because the triangular properties only start after the seed
    seed_len = len(seed)

    for i in idxs:
        #print(f'------------- CHECK {i} ------------')
        while True:
            #print(f'Starting at i = {i}')
            n = get_n(i, seed_len)
            k = get_k(i, n, seed_len)
            j = get_j(n, k)
            #print(f'...and make it j = {i}')
            i = j
            if i < len(s):
                passwd += s[i]
                break
    return passwd

TEST_DATA = '''Seed: abcde
Password start: 60
Password length: 8'''

print(f'Day {DAY} of Advent of Code!')
print('Testing...')
seed, start, pass_length = parse_data(TEST_DATA)
s = build_string(seed, start, pass_length)
print('Short string (naive):', solve_naive(s) == 'dceacbed')
print('Short string (triangular numbers)', solve_with_math(s, seed, start, pass_length) == 'dceacbed')
print('Long string (triangular numbers)', solve_with_math(s, seed, start+100000000000000, pass_length) == 'edebcaac')


input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    seed, start, pass_length = parse_data(data)
    s = build_string(seed, start, pass_length)
    print('Short string (naive):', solve_naive(s))
    print('Short string (triangular numbers)', solve_with_math(s, seed, start, pass_length))
    print('Long string (triangular numbers)', solve_with_math(s, seed, start+100000000000000, pass_length))
