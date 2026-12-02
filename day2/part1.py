# find distance robot travels if it goes to waypoints in order of ROYGBV

import sys

waypoints = list(sys.stdin.read().strip())

order = "roygbv"

last_waypoint = waypoints[0]
distance = 0

def find_distance(old_point, new_point):
    displacement = order.index(new_point) - order.index(old_point)
    if displacement > 0:
        new_distance = displacement
    else:
        new_distance = (order.index("v") - order.index(old_point)) + (order.index(new_point)) + 1

    return new_distance

distance += find_distance("r", last_waypoint)

for i in range(1, len(waypoints)):
    distance += find_distance(last_waypoint, waypoints[i])
    last_waypoint = waypoints[i]

print(distance)
