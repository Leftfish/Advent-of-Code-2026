import os

DAY = 4

TEST_DATA = '''rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???'''

TEST_DATAA = '''????r?o?
o???b?g
??oyo??v
??b?g
??v?gg??'''

def parse_data(data):
    return data.splitlines()


barcodes = parse_data(TEST_DATA)
barcodes = parse_data(TEST_DATAA)

# 0-1 nieznanych = 1 instrukcja
# instrukcja nigdy nie będzie krótsza niż liczba różnych kolorków ani dłuższa niż długość paska
# ??bg?v?? najprostszy rrbgrv ale da się prościej: b:2 g:3 v:5 rvbg 
# 

from collections import defaultdict
r = 0

for barcode in barcodes:
    indices = defaultdict(list)
    for i, c in enumerate(barcode):
        if c != '?':
            indices[c].append(i)
    # e.g. 'rgbrgbrgbr -> {'r': [0, 3, 6, 9], 'g': [1, 4, 7], 'b': [2, 5, 8]}'
    
    minimum, maximum = max(1, len(indices)), len(barcode) + 1
    # minimum instructions = 1 or the number of distinct colors
    # maximum instructions = the length of the barcode
     
    for i in range(minimum, maximum):
        test = []
        idx_to_char = defaultdict(set)
        distinct = sum(len(pos) for pos in indices.values())
        for k, vs in indices.items():
            checks = []
            for v in vs:
                print(barcode, f'k = {k}, i = {i}, v = {v}, v % i = {v%i}', barcode[v%i] in (k, '?'))
                checks.append(barcode[v%i] in (k, '?'))
                idx_to_char[v%i].add(k)
            test.append(all(checks))

        if all(test) and all([len(x) == 1 for x in idx_to_char.values()]):
            print(f'{barcode} -> {i}')
            r += i
            break
        else:
            print(f'{barcode} -> FAIL at {i}')
            
print(r)

print(f'Day {DAY} of Advent of Code!')
print('Testing...')

input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    barcodes = parse_data(data)

r = 0

for barcode in barcodes:
    indices = defaultdict(list)
    for i, c in enumerate(barcode):
        if c != '?':
            indices[c].append(i)
    # e.g. 'rgbrgbrgbr -> {'r': [0, 3, 6, 9], 'g': [1, 4, 7], 'b': [2, 5, 8]}'
    
    minimum, maximum = max(1, len(indices)), len(barcode) + 1
    # minimum instructions = 1 or the number of distinct colors
    # maximum instructions = the length of the barcode
     
    for i in range(minimum, maximum):
        test = []
        idx_to_char = defaultdict(set)
        distinct = sum(len(pos) for pos in indices.values())
        for k, vs in indices.items():
            checks = []
            for v in vs:
                print(barcode, f'k = {k}, i = {i}, v = {v}, v % i = {v%i}', barcode[v%i] in (k, '?'))
                checks.append(barcode[v%i] in (k, '?'))
                idx_to_char[v%i].add(k)
            test.append(all(checks))

        if all(test) and all([len(x) == 1 for x in idx_to_char.values()]):
            print(f'{barcode} -> {i}')
            r += i
            break
        else:
            print(f'{barcode} -> FAIL at {i}')
            
print(r)