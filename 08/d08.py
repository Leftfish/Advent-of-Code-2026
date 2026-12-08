import os

from math import isqrt

DAY = 8

TEST_DATA = '''Seed: abcde
Password start: 60
Password length: 8'''

TEST_DATA = '''Seed: nrjgmfpv
Password start: 1492
Password length: 16'''

def parse_data(data):
    lines = [l.split(': ')[1] for l in data.splitlines()]
    seed, start, length = lines[0], int(lines[1]), int(lines[2])
    return seed, start, length

def solve_naive(seed, start, length):
    i = 0
    s = seed
    while len(s) < start + length:
        s = s + s[i-1:1+(i-1)*2][::-1]
        i += 1
        #print(i, s)
    return s

seed, start, length = parse_data(TEST_DATA)
length = 100
s = solve_naive(seed, start, length)
print(s)
get_n = lambda i, SL: (1 + isqrt(8 * (i - SL) + 1)) // 2
get_k = lambda i, n, SL: i - SL - n * (n - 1) / 2
get_j = lambda n, k: int(2 * n - 2 - k)

seed, start, length = parse_data(TEST_DATA)
start += 100000000000000
idxs = list(range(start-1,start+length-1))


SL = len(seed)
x = ''
for i in idxs:
    print(f'------------- CHECK {i} ------------')

    while True:
        try:
            print(f'Starting at i = {i}')
            n = get_n(i, SL)
            k = get_k(i, n, SL)
            j = get_j(n, k)
            print(f'...and make it j = {i}')
            i = j
            if i < len(s):
                print(s[i])
                x += s[i]
                break
        except:
            print(s[i])
            x += s[i]
            

print(x)









print(f'Day {DAY} of Advent of Code!')
print('Testing...')
#print(solve_naive(TEST_DATA))
input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    #print(solve_naive(data))