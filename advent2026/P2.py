
with open('P2_input.txt', 'r') as f:
    input_seq = f.read().strip()

# Part 1 - Brute Force
waypoints = 'roygbv' * (len(input_seq) + 1)

distance, start = 1, 1
curr = start

for target in input_seq:
    while target != waypoints[curr]:
        curr += 1

    distance += curr - start
    start = curr
    curr += 1

print(distance)

# Part 1 - Optimized
waypoint_map = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6,
}

start = 'r'
distance = 0
for target in input_seq:
    # Case 1: Smaller or equal waypoint - one block away
    if waypoint_map[target] <= waypoint_map[start]:
        distance += (len(waypoint_map) - waypoint_map[start]) + waypoint_map[target]

    # Case: Greater waypoint - within same block
    else: 
        distance += waypoint_map[target] - waypoint_map[start]

    start = target

print(distance)

# Part 2:
