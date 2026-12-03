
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
#input_seq = 'vrvbvg' #33
#input_seq = 'groovyyoyo' #55

def get_distance(target, start='r') -> int:
    # Case 1: Smaller or equal waypoint - one block away
    if waypoint_map[target] <= waypoint_map[start]:
        return (len(waypoint_map) - waypoint_map[start]) + waypoint_map[target]

    # Case: Greater waypoint - within same block
    else: 
        return waypoint_map[target] - waypoint_map[start]

start = 'r'
max_idx = None
max_distance = 0
rearr_seq = ""
total_distance = 0
input_seq = [c for c in input_seq]
input_seq_length = len(input_seq)
while len(rearr_seq) < input_seq_length:

    for i, target in enumerate(input_seq):
        distance = get_distance(target, start)
        if distance > max_distance:
            max_distance=distance
            max_idx= i

    total_distance += get_distance(input_seq[max_idx], start)
    start = input_seq[max_idx]
    rearr_seq += input_seq.pop(max_idx)
    max_distance = 0
    max_idx=None

print(rearr_seq, ":", total_distance)


