with open('P4_input.txt', 'r') as f:
    input_seq = f.read()

input_seq = input_seq.strip().split("\n")

"""
# Example:
input_seq=[
"rgbrgbrgbr",      #3
"?rv",             #2
"o??v???y",        #5
"??bg?v??",        #4
"??b?????",        #1
"???",             #1
]
# sum = 16
"""

one_long_barcode = True
if one_long_barcode:
    input_seq = ["".join(input_seq)]

rolling_sum = 0
for sequence in input_seq:
    pattern_length = 1
    while pattern_length < len(sequence):

        candidate_pattern = sequence[0:pattern_length]
        sub_sequences = [sequence[i:i+pattern_length] for i in range(0, len(sequence), pattern_length)]

        pattern = ""
        valid_pattern = [False] * pattern_length
        for i in range(len(sub_sequences[0])):
            letter_set = set()
            for sub_sequence in sub_sequences:
                if i < len(sub_sequence) and sub_sequence[i] != '?':
                    letter_set.add(sub_sequence[i])

            if len(letter_set) == 0:
                pattern += '?'
                valid_pattern[i] = True
                continue
            elif len(letter_set) == 1:
                pattern += next(iter(letter_set))
                valid_pattern[i] = True
                continue
            else:
                break

        if all(valid_pattern):
            break

        pattern_length += 1

    rolling_sum += pattern_length
    print(f'{sequence} - pattern: {pattern} - length: {pattern_length}')

print('Sum:', rolling_sum)