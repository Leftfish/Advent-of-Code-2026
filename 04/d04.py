import os

from collections import defaultdict

DAY = 4

def count_instructions(barcodes):
    result = 0
    for barcode in barcodes:
        indices = defaultdict(list)
        for i, c in enumerate(barcode):
            if c != '?':
                indices[c].append(i)
        # e.g. 'rgbrgbrgbr -> {'r': [0, 3, 6, 9], 'g': [1, 4, 7], 'b': [2, 5, 8]}'
        
        minimum, maximum = max(1, len(indices)), len(barcode) + 1
        # minimum instructions = 1 or the number of distinct colors
        # maximum instructions = the length of the barcode
        
        for instr_len in range(minimum, maximum):
            idx_to_color = defaultdict(set)
            for k, vs in indices.items():
                for v in vs:
                    idx_to_color[v %instr_len].add(k)

            # idx_to_color: allows to check if we might have duplicate letters in the same position
            
            if all([len(color) == 1 for color in idx_to_color.values()]):
                result += instr_len
                break

    return result

TEST_DATA = '''rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???'''

TEST_DATA_2 = '''rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r'''

print(f'Day {DAY} of Advent of Code!')
print('Testing...')
print('Many barcodes:', count_instructions(TEST_DATA.splitlines()) == 16)
print('One barcode:', count_instructions(TEST_DATA_2.replace('\n', '').splitlines()) == 16)


input_path = f"{os.getcwd()}\\{str(DAY).zfill(2)}\\inp"
with open(input_path, mode='r', encoding='utf-8') as inp:
    print('Solution...')
    data = inp.read()
    print('Many barcodes:', count_instructions(data.splitlines()))
    print('One barcode:', count_instructions(data.replace('\n', '').splitlines()))
