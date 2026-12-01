import os

from collections import Counter
from math import prod
import heapq

def parse_data(data):
    return list(map(int, data.splitlines()))

def top_n(ids, k):
    return prod([item[0] for item in heapq.nlargest(k, Counter(ids).items(), key=lambda i: i[1])])

def bottom_n(ids, k):
    return prod([item[0] for item in heapq.nsmallest(k, Counter(ids).items(), key=lambda i: i[1])])


DAY = 1
TEST_DATA = '''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76'''

print(f'Day {DAY} of Advent of Code!')
print('Testing...')
data = parse_data(TEST_DATA)
print('Best three: ', top_n(data, 3) == 186276)
print('Worse three: ', bottom_n(data, 3) == 193050)

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = parse_data(inp.read())
    print('Best three: ', top_n(data, 3))
    print('Worse three: ', bottom_n(data, 3))
