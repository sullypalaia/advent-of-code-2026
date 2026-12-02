#identify 3 most common ids and multiply them together

import sys

ids = list(map(int, sys.stdin.read().strip().split()))

appearances = {}

for id in ids:
    if id in appearances:
        appearances[id] += 1
        continue
    appearances[id] = 1

def num_appearances(value):
    return appearances[value]

common = sorted(appearances, key=num_appearances, reverse=True)[:3]

result = 1
for value in common:
    result *= value

print(result)
