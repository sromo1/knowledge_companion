with open('P7_input.txt', 'r') as f:
    input_seq = f.read()

input_seq = input_seq.strip().split('\n')

instructions = {}
for raw_instruction in input_seq:
    first_space = raw_instruction.find(" ")
    subject = raw_instruction[:first_space].strip()
    predicate = raw_instruction[first_space:].strip()
    instructions[subject] = predicate

if len(input_seq) != len([k for k in instructions.keys()]):
    print("Instructions not unique, keys are repeated.")

# --------------------------------
# Method 2 - Gaussian Elimination
# --------------------------------

# Step 1: Get all points related to 'X'
def extract_points(instruction):
    first_space = instruction.find(" ")
    point0 = instruction[:first_space].strip()
    rest_instruction = instruction[first_space:].strip()
    if "is between" in rest_instruction:
        point1, point2 = rest_instruction.replace("is between ", "").split(" and ")
        return [point0, point1, point2]

    elif "from" in rest_instruction:
        point1 = rest_instruction.split("from ")[-1]
        return [point0, point1]
    else:
        return [point0]

from collections import defaultdict, deque
instruction_numbers_by_point = defaultdict(list)
instruction_numbers = dict()
for i, raw_instruction in enumerate(input_seq):
    all_points = extract_points(raw_instruction)
    if len(all_points) >= 1:
        for point in all_points:
            instruction_numbers_by_point[point].append(i)
    instruction_numbers[i] = raw_instruction

target_point = 'X'
queue = deque([target_point])
required_points = set()
required_instructions = set()
while queue:
    curr = queue.popleft()
    nums = instruction_numbers_by_point[curr]
    for n in nums:
        raw_instruction = instruction_numbers[n]
        required_instructions.add(raw_instruction)
        next_points = extract_points(raw_instruction)
        not_seen = set(next_points) - required_points
        if not_seen:
            required_points.update(not_seen)
            queue.extend([point for point in not_seen])

print(len(required_points), "points required to solve ", target_point)

number2point = dict()
point2number = dict()
for i, point in enumerate(required_points):
    number2point[i] = point
    point2number[point] = i

X_mat = []
X_b = []
Y_mat = []
Y_b = []
for instruction in required_instructions:
    X_row = [0]*(len(required_points))
    Y_row = X_row.copy()
    all_points = extract_points(instruction)

    # Case 1: POINT is at X,Y
    if len(all_points) == 1:
        X_row[point2number[all_points[0]]] = 1
        Y_row[point2number[all_points[0]]] = 1
        X_val, Y_val = instruction.split(' ')[-1].split(',')
        X_b.append(float(X_val))
        Y_b.append(float(Y_val))

    # Case 2: POINT is dx,dy from A
    elif len(all_points) == 2:
        X_row[point2number[all_points[0]]] = 1
        Y_row[point2number[all_points[0]]] = 1
        X_row[point2number[all_points[1]]] = -1
        Y_row[point2number[all_points[1]]] = -1
        X_val, Y_val = instruction.split(' ')[2].split(',')
        X_b.append(float(X_val))
        Y_b.append(float(Y_val))    

    elif len(all_points) == 3:
        X_row[point2number[all_points[0]]] = 1
        Y_row[point2number[all_points[0]]] = 1        
        X_row[point2number[all_points[1]]] = -1/2
        Y_row[point2number[all_points[1]]] = -1/2
        X_row[point2number[all_points[2]]] = -1/2
        Y_row[point2number[all_points[2]]] = -1/2
        X_b.append(0.0)
        Y_b.append(0.0) 

    else:
        raise ValueError(f'Instruction has more than 3 points: {instruction}')

    X_mat.append(X_row)
    Y_mat.append(Y_row)

import numpy as np
X_positions, _, _, _ = np.linalg.lstsq(np.array(X_mat), np.array(X_b), rcond=None)
Y_positions, _, _, _ = np.linalg.lstsq(np.array(Y_mat), np.array(Y_b), rcond=None)

target_idx = point2number[target_point]
print(f"{target_point} at: [{round(X_positions[target_idx])},{round(Y_positions[target_idx])}]")