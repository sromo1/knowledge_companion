seed = 'vnjqwtdb'
password_start = 1683
password_length = 16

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
