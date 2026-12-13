with open('P3_input.txt', 'r') as f:
    input_seq = f.read()

input_seq = input_seq.strip().split("\n")

n_squares = 0
upper_left = None
upper_right = None
for row in range(len(input_seq)):
    i_col = 0
    while i_col < len(input_seq[row]):

        if input_seq[row][i_col] == '#' and upper_left is None:
            upper_left = (row, i_col)
        
            for col in range(i_col+1, len(input_seq[row])):
                if input_seq[row][col] == '#' and upper_left is not None:
                    upper_right = (row, col)
                    side = upper_right[1] - upper_left[1]
                    lower_left = (upper_left[0] + side, upper_left[1])
                    lower_right = (upper_right[0] + side, upper_right[1])
                    if len(input_seq)-1 - row >= side:
                        if input_seq[lower_left[0]][lower_left[1]] == input_seq[lower_right[0]][lower_right[1]] == '#':
                            n_squares += 1
                upper_right= None

        upper_left = None
        i_col += 1 
print(f'n_squares: {n_squares}')


# Efficient solution
def calculate_expected_corners(A: tuple[int, int], C: tuple[int, int]):
    """
    Assuming A [x1, y1] and C[x2, y2] are corners of a square.
    """
    midpoint_x = (C[0] + A[0]) / 2
    midpoint_y = (C[1] + A[1]) / 2 
    midpoint = (midpoint_x, midpoint_y)

    B_x = midpoint_x - ((C[1] - A[1]) / 2)
    B_y = midpoint_y + ((C[0] - A[0]) / 2)
    B = (int(B_x) if B_x.is_integer() else None, int(B_y) if B_y.is_integer() else None)

    D_x = midpoint_x + (C[1] - A[1]) / 2
    D_y = midpoint_y - (C[0] - A[0]) / 2
    D = (int(D_x) if D_x.is_integer() else None, int(D_y) if D_y.is_integer() else None)

    return B, D

from itertools import combinations

horizontal_only = False
locations = set()
for r, row in enumerate(input_seq):
    for c, col in enumerate(row):
        if col == '#':
            locations.add((r, c))

seen_squares = set()
for A, C in combinations(locations, 2):
    B, D = calculate_expected_corners(A, C)

    if horizontal_only and (A[1] - C[1]) != (A[0] - C[0]):
        continue

    # Skip invalid points
    if None in B or None in D:
        continue


    # Check if B, D exist
    if B in locations and D in locations:
        seen_squares.add(frozenset({A, B, C, D}))

print('n_squares:', len(seen_squares))