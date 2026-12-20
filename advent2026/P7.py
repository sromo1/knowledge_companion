with open('P7_input.txt', 'r') as f:
    input_seq = f.read()

input_seq = input_seq.strip().split('\n')

instructions, locations = {}, {}
for raw_instruction in input_seq:
    first_space = raw_instruction.find(" ")
    subject = raw_instruction[:first_space].strip()
    predicate = raw_instruction[first_space:].strip()
    instructions[subject] = predicate

    if "is at" in predicate:
        location = predicate[predicate.find("is at")+6:].split(',')
        locations[subject] = [int(loc) for loc in location]


assert len(instructions) == len(set([k for k in instructions.keys()])), "Instructions not unique, keys are repeated."

def solve_point(point, visiting=None):
    if visiting is None:
        visiting = set()

    if point in locations:
        return locations[point]
    
    if point in visiting:
        return None
    
    visiting.add(point)
    try:
        # Case 2: Point instructions give explicit "between" or "from"
        if point in instructions:
            instruction = instructions[point]            

            if "is between" in instruction:
                point1, point2 = instruction.replace("is between ", "").split(" and ")
                coords1 = solve_point(point1, visiting)
                coords2 = solve_point(point2, visiting)
                if coords1 is not None and coords2 is not None:
                    point_location =  [(coords1[0] + coords2[0])//2, (coords1[1] + coords2[1])//2]
                    locations[point] = point_location
                    return point_location

            else:
                dx, dy = [int(delta) for delta in instruction[3:instruction.find(" from ")].strip().split(",")]
                reference = instruction.split()[-1]
                ref_coords = solve_point(reference, visiting)
                if ref_coords is not None:
                    point_location = [ref_coords[0]+dx, ref_coords[1]+dy]
                    locations[point] = point_location
                    return point_location

        # Case 3: Point instructions implicit (on right hand side)
        for middle, instruction in instructions.items():
            if middle in visiting:
                continue

            # Case A: "Is between" - Point is an Edge
            if "is between" in instruction:
                point1, point2 = instruction.replace("is between ", "").split(" and ")
                if point in (point1, point2):
                    other_point = point2 if point1==point else point1
                    coords_other = solve_point(other_point, visiting)
                    coords_middle = solve_point(middle, visiting)
                    if coords_other is not None and coords_middle is not None:
                        point_location =  [(2*coords_middle[0] - coords_other[0]), 2*coords_middle[1] - coords_other[1]]
                        locations[point] = point_location
                        return point_location

            # Case B: "From" - point is the reference
            elif " from " in instruction:
                if point == instruction.split(" from ")[-1]:
                    dx, dy = [int(delta) for delta in instruction[3:instruction.find(" from ")].strip().split(",")]
                    ref_coords = solve_point(middle, visiting)
                    if ref_coords is not None:
                        point_location = [ref_coords[0]-dx, ref_coords[1]-dy]
                        locations[point] = point_location
                        return point_location  
    finally:
        visiting.remove(point)


shovel_location = solve_point("SHOVEL")
# SHOVEL at 10364,15127
print("SHOVEL at:", shovel_location)
assert shovel_location == [10364,15127], "Solution can no longer find SHOVEL, something broke"
print("X at: ", solve_point("X"))

print('HSGQ:', solve_point("HSGQ"))
print('SCPTNS:', solve_point("SCPTNS"))