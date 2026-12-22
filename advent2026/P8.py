seed = 'vnjqwtdb'
password_start = 1683
password_length = 16

# test
seed = 'abcde'
password_start = 60
password_length = 8

def extend_seed(seed, step) -> str:
    if step <= 0:
        return seed

    for n in range(1, step+1):
        start_idx = n - 1
        end_idx = start_idx + n
        curr = seed + seed[start_idx: end_idx][::-1]
        seed = curr

    return curr 

steps = password_start + password_length + len(seed)
extended_seed = extend_seed(seed, steps)
password = extended_seed[password_start-1: password_start-1 + password_length]
print(f'Part 1 - Password: {password}')

'''
Step 1:
abcde
^    v
abcdea

Step 2:
abcdea
 ^^   vv
abcdeacb

Step 3:
abcdeacb
  ^^^   vvv
abcdeacbedc

Step 4:
abcdeacbedc
   ^^^^    vvvv
abcdeacbedccaed

Step 5:
abcdeacbedccaed
    ^^^^^      vvvvv
abcdeacbedccaedebcae

Step 6:
abcdeacbedccaedebcae
     ^^^^^^         vvvvvv
abcdeacbedccaedebcaecdebca
'''

def seed_length_at(steps, seed=seed):
    return len(seed) + steps*(steps+1)//2

# Find the minimum steps needed to calculate password
# seed_length_at(N) >= password_start + password_length - 1
length = 0
max_N = (password_start + password_length -1)
min_N = 0
while length <= password_start + password_length - 1:
    N = min_N + (max_N - min_N)//2
    length = seed_length_at(N)



password_start = password_start + 100000000000000
expected_pass = 'edebcaac'
print(len(extended_seed))