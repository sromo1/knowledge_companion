
with open('P6_input.txt', 'r') as f:
    input_seq = f.read()

target_node = 2026 
locations = {
    1: (47, 30),
    2: (29,59),
    3: (56,35),
}


## Test Case:
#input_seq ="""
#7-8
#6-9,8
#1-4,6
#5-7,6,2
#9-2,4
#3-1
#8-3
#"""
#target_node = 7 # at (12, 22)
#locations = {
#    1: (11, 20),
#    2: (10, 22),
#    3: (12, 20),
#}

input_seq = input_seq.strip().split('\n')

from collections import defaultdict, deque

instructions = defaultdict(set)
for row in input_seq:
    instruction_line = row.split('-')
    origin = int(instruction_line[0])
    destinations = [int(node) for node in instruction_line[1].split(',')]
    instructions[origin].update(destinations)

    for destination in destinations:
        instructions[destination].add(origin)

unfolded = {}
corners = set()
for k, v in instructions.items():
    unfolded[k] = list(v)
    if len(v) == 2:
        corners.add(k)
assert len(corners) == 4, f"Error: expected 4 corners, found {len(corners)}: {corners}"

print(unfolded)
print('corners:', corners)

visited: set[int] = corners
queue = deque(list(visited))
while len(queue) > 1:
    current = queue.popleft()
    neighbors = unfolded[current]

    for nxt in neighbors:
        if nxt not in visited:
            visited.add(nxt)
            queue.append(nxt)

print('center:', queue.pop())
print()


def find_shortest_distance(start_node, target_node, unfolded):
    visited = {start_node}
    queue = deque([(start_node, 0)])

    while queue:
        curr, distance = queue.popleft()
        neighbors = unfolded[curr]
        distance += 1

        for nxt in neighbors:
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, distance))

            if nxt == target_node:
                return distance

distances = []
anchors = [v for v in locations.values()]

for known_node in locations.keys():
     distances.append(find_shortest_distance(known_node, target_node, unfolded))

print('node_ids: ', [k for k in locations.keys()])
print('anchors: ', anchors)
print('distances: ', distances)

# Traverse frontier for d1 steps
def solve_coordinate(anchors, distances):

    visited = {anchors[0]}
    distance = 0
    queue = deque([(anchors[0], distance)])

    # Edge case: target point is the first point
    if distances[0] == distance:
        return anchors[0]

    while queue:
        current, distance = queue.popleft()

        neighbors = [
            (current[0] -1 , current[1] + 0),
            (current[0] +1 , current[1] + 0),
            (current[0] +0 , current[1] + 1),
            (current[0] +0 , current[1] - 1),
            ]
        distance += 1

        for nxt in neighbors:
            if nxt not in visited and distance <= distances[0]:
                queue.append((nxt, distance))
                visited.add(nxt)

                if distance == distances[0]:
                    x = nxt[0]
                    y = nxt[1]
    
                    check_d2 = abs(x-anchors[1][0]) + abs(y-anchors[1][1]) == distances[1]
                    check_d3 = abs(x-anchors[2][0]) + abs(y-anchors[2][1]) == distances[2]
    
                    if check_d2 and check_d3:
                        return (x, y)

print(f'location of target_node {target_node}: {solve_coordinate(anchors, distances)}')