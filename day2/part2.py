# find rearrangement that maximizes distance robot travels if it goes to waypoints in order of ROYGBV

import sys

waypoints = list(sys.stdin.read().strip())

order = "roygbv"

def find_distance(old_point, new_point):
    displacement = order.index(new_point) - order.index(old_point)
    if displacement > 0:
        new_distance = displacement
    else:
        new_distance = (order.index("v") - order.index(old_point)) + (order.index(new_point)) + 1

    return new_distance

distance = 0

waypoints.insert(0, "r")

for i in range(len(waypoints) - 1):
    max_distance = 0
    new_waypoint_idx = i
    for j in range(i + 1, len(waypoints)):
        new_distance = find_distance(waypoints[i], waypoints[j])
        if new_distance > max_distance:
            max_distance = new_distance
            new_waypoint_idx = j

    distance += max_distance
    waypoints[i + 1], waypoints[new_waypoint_idx] = waypoints[new_waypoint_idx], waypoints[i + 1]

print(distance)
