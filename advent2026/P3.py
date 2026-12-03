with open('P3_input.txt', 'r') as f:
    input_seq = f.read()


input_seq = """
.#..#
.....
.....
.#..#
.....
"""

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
from collections import defaultdict
from itertools import combinations

locations = set()
cols_by_row = defaultdict(list)
for r, row in enumerate(input_seq):
    for c, col in enumerate(row):
        if col == '#':
            locations.add((r, c))
            cols_by_row[r].append(c) 

n_squares = 0
for r, cols in cols_by_row.items():
    print(r, cols)