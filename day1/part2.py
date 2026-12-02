#identify 3 least common ids and multiply them together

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

common = sorted(appearances, key=num_appearances, reverse=False)[:3]

result = 1
for value in common:
    print(value)
    result *= value

print(result)
