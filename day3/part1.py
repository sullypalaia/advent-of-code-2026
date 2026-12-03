# count the number of trees arranged in a square

# solution:

# 1: choose starting tree (t1)
# 2: search for a tree to the right of t1 (t2)
# 3: find the distance between the trees (d)
# 4: check for a tree to the right of t1 (t2) with distance d
# 5: check for a tree below t2 (t3) with distance d from t2

import sys

forest = list(sys.stdin.read().strip().split())

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

def find_squares(t1: Point) -> int:
    num_squares = 0
    for i in range(t1.x + 1, len(forest[0])):
        try:
            if forest[t1.y][i] == '#':
                y = t1.y + (i - t1.x)
                print(f"found another tree at {i}, {t1.y}")
                print(f"searching for trees at y={y}")
                if forest[y][t1.x] == '#' and forest[y][i] == '#':
                    print("square found")
                    num_squares += 1
        except IndexError:
            break
    
    print(f"found {num_squares} trees; looking for new trees")
    return num_squares

total_squares = 0

for i in range(len(forest)):
    for j in range(len(forest[0])):
        if forest[i][j] == '#':
            print(f"found a tree at {j}, {i}")
            total_squares += find_squares(Point(j, i))
            print("")

print(f"there is a total of {total_squares} squares")
