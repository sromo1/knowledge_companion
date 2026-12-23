seed = 'vnjqwtdb'
password_start = 1683 + 100000000000000
password_length = 16

import math

def seed_length(n, seed=seed):
    return len(seed) + n * (n + 1) // 2

def find_step(pos, seed=seed):
    # Find k >= 1 such that seed_length(k - 1) <= pos < seed_length(k)
    m = pos - len(seed)
    # Solve k*(k - 1) // 2 <= m
    k = (1 + math.isqrt(1 + 8 * m)) // 2
    return k

def char_at(pos, seed=seed):
    # Base case: read directly from the seed
    if pos < len(seed):
        return seed[pos]

    # Step that appended index `pos`
    k = find_step(pos, seed)
    offset = pos - seed_length(k - 1, seed)
    src_pos = (2 * k - 2) - offset
    return char_at(src_pos, seed)

password = ''
for i in range(password_start-1, password_start + password_length -1):
    password += char_at(i)

print(f'password: ', password)