with open('P3_input.txt', 'r') as f:
    input_seq = f.read()

input_seq = """
#...#
.....
.....
.....
#...#
"""
print(input_seq)
input_seq = input_seq.strip().split("\n")

print(input_seq[0][0])