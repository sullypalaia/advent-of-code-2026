# count the number of trees arranged in a square; some are rotated

# solution:

# 1: choose a starting tree (t1)
# 2: move to the right of the starting tree a distance d1 (p1.x - t1.x)
# 3: check for a tree t2 at p1 (d1, t1.y)
# 4: if there is no tree at p1, try a range (p1.x, p1.y + 1) to (p1.x, len(col))
# 5: if a tree t2 is found in step 4 at p2, keep track of dx (d1) and dy (p2.y - p1.y)
# 6: check if there are trees that can make up the bottom left and top left as well

import sys

forest = list(sys.stdin.read().strip().split())

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

def find_squares(t1: Point) -> int:
    num_squares = 0
    for x in range(t1.x + 1, len(forest[0])):
            for y in range(t1.y, len(forest)):
                try:
                    if forest[y][x] == '#':
                        print(f"found another tree at {x}, {y}")
                        dx = x - t1.x
                        dy = y - t1.y
                        if t1.x - dy < 0:
                            raise IndexError

                        if forest[t1.y + dx][t1.x - dy] == '#' and forest[y + dx][x - dy] == '#':
                            print("square found")
                            num_squares += 1
                except IndexError:
                    print("searching out of bounds")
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
