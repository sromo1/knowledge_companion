from collections import Counter

with open("P1_input.txt", 'r') as f:
    buffer = f.read()
    buffer = buffer.strip().split('\n')

counts = Counter(buffer)
top_n = 3

# Part 1
result = 1
for val, _ in counts.most_common(top_n):
    result *= int(val)
print(result)

# Part 2
result = 1
for val, _ in counts.most_common()[-top_n:]:
    result *= int(val)
print(result)
