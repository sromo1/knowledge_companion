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



def solve_point(point):
    if point in locations.keys():
        return locations[point]
    
    instruction = instructions[point]            

    if "is between" in instruction:
        point1, point2 = instruction.replace("is between ", "").split(" and ")
        coords1 = solve_point(point1)
        coords2 = solve_point(point2)
        point_location =  [(coords1[0] + coords2[0])//2, (coords1[1] + coords2[1])//2]
        locations[point] = point_location
        return point_location

    else:
        dx, dy = [int(delta) for delta in instruction[3:instruction.find(" from ")].strip().split(",")]
        reference = instruction[instruction.rfind(" ")+1:].strip()
        x, y = solve_point(reference)
        point_location = [x+dx, y+dy]
        locations[point] = point_location
        return point_location
    
"""
    else:
        print(f"No instructions for point: {point}, trying neighbors")
        for point1, instruction in instructions.items():
            if point in instruction:
                print(instruction)
                point2_candidates = {instruction[instruction.rfind(" ")+1:].strip(), instruction[len("is between "):instruction.find(" and ")].strip()}
                point2_candidates.remove(point)
                point2 = point2_candidates.pop()
                coord1 = solve_point(point1)
                coord2 = solve_point(point2)
                return [2*coord1[0]-coord2[0], 2*coord1[1]-coord2[1]]
        return None 
"""

shovel_location = solve_point("SHOVEL")
# SHOVEL at 10364,15127
print("SHOVEL at:", shovel_location)
assert shovel_location == [10364,15127], "SHOVEL broke"
print("X at: ", solve_point("X"))