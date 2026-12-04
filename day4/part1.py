# find the smallest number of instructions (colors) to create a barcode; '?' in the input represents a wildchar

# solution:

# 1: read through each barcode

# 2: read through each color in the barcode beginning at index 1, keeping track of the current pattern

# 3: keep track of pattern (initial: barcode[0]), pattern_idx (initial: 0), num_repeats (initial: 0)

# 4: go to the next color:

# - 2: if the color is not equal to pattern[pattern_idx]:
#   - 1: set pattern_idx to 0
#   - 2: set pattern to the beginning of the line to the current position

# - 3: if pattern_idx == len(pattern) - 1, then reset pattern_idx

import sys

barcodes = sys.stdin.read().split()

total_instructions = 0

for barcode in barcodes:
    pattern = barcode[0]
    pattern_idx = 0
    for i in range(len(barcode)):
        if barcode[i] != pattern[pattern_idx]:
            pattern = barcode[0 : i + 1]
            print(f"new pattern is {pattern}")
            pattern_idx = 0
            continue

        if pattern_idx == len(pattern) - 1:
            pattern_idx = 0
        else:
            pattern_idx += 1

    total_instructions += len(pattern)

print(total_instructions)
