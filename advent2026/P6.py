
with open('P6_input.txt', 'r') as f:
    input_seq = f.read()

input_seq = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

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


target_node = 7 # (12, 22) for first example of locations using real data, (3,3) for second using test input_seq

locations = {
    1: (11, 20),
    2: (10, 22),
    3: (12, 20),
}

# Test
"""
4 - 9 - 2
|   |   |
1 - 6 - 5
|   |   |
3 - 8 - 7
"""
unfolded = {
    4 : [1, 9],
    9 : [2, 4, 6],
    2 : [5, 9],
    1 : [4, 6, 3],
    6 : [1, 9, 5, 8],
    5 : [2, 6, 7],
    3 : [1, 8],
    8 : [3, 6, 7],
    7 : [5, 8],
}
locations = {
    4: (0, 0),
    8: (2,1),
    5: (1,2),
}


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

def solve_target_coordinate(distances, anchors):
    d1, d2, d3 = distances
    (x1, y1), (x2, y2), (x3, y3) = anchors



print(solve_target_coordinate(distances, anchors))

