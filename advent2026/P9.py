with open('P9_input.txt', 'r') as f:
    input_seq = f.read()

input_seq = input_seq.strip()
input_seq = input_seq.split('\n')

mainboard = []
for row in input_seq:
    mainboard.append([trace for trace in row])

def get_blocked(mainboard, row, column) -> set:
    blocked= set()
    if row == 0 or mainboard[row-1][column] in ('#', '-', 'L', 'J'):
        blocked.add('UP')
    if row == len(mainboard)-1 or mainboard[row+1][column] in ('#', '-', '7', 'F'):
        blocked.add('DOWN')
    if column == 0 or mainboard[row][column-1] in ('#', '|', 'J', '7'):
        blocked.add('LEFT')
    if column == len(mainboard[row])-1 or mainboard[row][column+1] in ('#', '|', 'F', 'L'):
        blocked.add('RIGHT')
    return blocked

def get_required(mainboard, row, column) -> set:
    required = set()
    if row > 0 and mainboard[row-1][column] in ('|', '7', 'F'):
        required.add('UP')
    if row < len(mainboard)-1 and mainboard[row+1][column] in ('|', 'J', 'L'):
        required.add('DOWN')
    if column > 0 and mainboard[row][column-1] in ('-', 'L', 'F'):
        required.add('LEFT')
    if column < len(mainboard[row])-1 and mainboard[row][column+1] in ('-', 'J', '7'):
        required.add('RIGHT')
    return required

def get_known_neighbors(mainboard, row, column) -> set:
    neighbors = set()# Candiate has 1 edge neighbor + 1 known neighbor
    if row == 0 or mainboard[row-1][column] not in ('.'):
        neighbors.add('UP')
    if row == len(mainboard)-1 or mainboard[row+1][column] not in ('.'):
        neighbors.add('DOWN')
    if column == 0 or mainboard[row][column-1] not in ('.'):
        neighbors.add('LEFT')
    if column == len(mainboard[row])-1 or mainboard[row][column+1] not in ('.'):
        neighbors.add('RIGHT')
    return neighbors

def find_patch(required):
    if required == {'UP', 'DOWN'}:
        return '|'
    if required == {'UP', 'RIGHT'}:
        return 'L'
    if required == {'UP', 'LEFT'}:
        return 'J'
    if required == {'LEFT', 'RIGHT'}:
        return '-'
    if required == {'LEFT', 'DOWN'}:
        return '7'
    if required == {'RIGHT', 'DOWN'}:
        return 'F'

def patch_mainboard(mainboard):
    mainboard_changed = True
    while mainboard_changed:
        mainboard_changed = False
        for row, mainboard_row in enumerate(mainboard):
            for column, trace in enumerate(mainboard_row):

                if trace != '.':
                    continue

                blocked = get_blocked(mainboard, row, column)
                required = get_required(mainboard, row, column)

                # Return None on dead ends:
                if len(required) > 2 or len(blocked) > 2:
                    return None
                if blocked.intersection(required):
                    return None

                if len(required) == 2:
                    # plug at mainboard[row][column] based on required
                    mainboard[row][column] = find_patch(required)
                    mainboard_changed = True

                elif len(blocked) == 2:
                    # plug at mainboard[row][column] based on blocked
                    required = {'UP', 'DOWN', 'LEFT', 'RIGHT'} - blocked
                    mainboard[row][column] = find_patch(required)
                    mainboard_changed = True

    return mainboard

mainboard = patch_mainboard(mainboard)

# Step 2: Time to print
base_print_time = {
    '|': 2 ,
    '-': 3 ,
    'F': 5 ,
    '7': 7 ,
    'L': 11,
    'J': 13,
}

def time_to_print(mainboard):
    # Position_factors
    position_factors = [[0] * len(mainboard[0]) for _ in range(len(mainboard))]
    for row, mainboard_row in enumerate(mainboard):
        for column, trace in enumerate(mainboard_row):
            if trace in ('.', '#'):
                continue
            else:
                position_factor = 1 + 1*row + 1000*column
                position_factors[row][column] = position_factor * base_print_time[trace]

    total_print_time = 0
    for row in position_factors:
        total_print_time += sum(row)
    return total_print_time

total_print_time = time_to_print(mainboard)
print("\nPart 1: Total print time:", total_print_time)

# --- Part 2 ---
trace_steps = {
    '-' : [(0, 1), (0, -1)],
    '|' : [(1, 0), (-1,0)],
    'J' : [(-1, 0), (0, -1)],
    'F' : [(1, 0), (0, 1)],
    'L' : [(-1, 0), (0, 1)],
    '7' : [(0, -1), (1, 0)],
}

def check_single_loop(mainboard):
    obstruction_counter = 0
    trace_counter = 0
    for row, mainboard_row in enumerate(mainboard):
        for column, trace in enumerate(mainboard_row):
            if trace == '#':
                obstruction_counter += 1
            else:
                trace_counter += 1
                start_point = (row, column)

    mainboard_size = len(mainboard) * len(mainboard[0])

    prev = None
    curr = start_point
    visited = set()

    while len(visited) < trace_counter:
        if curr in visited:
            return False

        r, c = curr
        trace = mainboard[r][c]

        moved = False
        for dr, dc in trace_steps[trace]:
            next = (r + dr, c + dc)
            if next == prev:
                continue
            else:
                prev = curr
                visited.add(curr)
                curr = next
                moved = True
                break
        if not moved:
            return False

    if mainboard_size - obstruction_counter == trace_counter and trace_counter == len(visited) and curr == start_point:
        return True
    else:
        return False

def get_candidates(required, blocked):
    candidates = {'|', '-', 'J', 'F', '7', 'L'}
    # Keep those in required
    if 'UP' in required:
        candidates = candidates.intersection({'|', 'L', 'J'})
    if 'DOWN' in required:
        candidates = candidates.intersection({'|', 'F', '7'})
    if 'LEFT' in required:
        candidates = candidates.intersection({'-', '7', 'J'})
    if 'RIGHT' in required:
        candidates = candidates.intersection({'-', 'L', 'F'})
    
    # Exclude those in blocked
    if 'UP' in blocked:
        candidates = candidates - {'|', 'J', 'L'}
    if 'DOWN' in blocked:
        candidates = candidates - {'|', 'F', '7'}
    if  'LEFT' in blocked:
        candidates = candidates - {'-', '7', 'J'}
    if 'RIGHT' in blocked:
        candidates = candidates - {'-', 'L', 'F'}
    return candidates
# 1. Precompute total non-'#' tiles once before solving
total_traces = sum(
    1 for row in mainboard for trace in row if trace != '#'
)

# 2. Replace find_candidate_trace with MRV (Minimum Remaining Values)
def find_mrv_trace(mainboard):
    best = None  # (row, column, candidates)
    for row, mainboard_row in enumerate(mainboard):
        for column, trace in enumerate(mainboard_row):
            if trace != '.':
                continue
            blocked = get_blocked(mainboard, row, column)
            required = get_required(mainboard, row, column)
            candidates = get_candidates(required, blocked)

            if not candidates:
                return None, None, set()  # Immediate dead end

            if best is None or len(candidates) < len(best[2]):
                best = (row, column, candidates)
                if len(candidates) == 1:
                    return best
    return best if best is not None else (None, None, None)

# 3. Early mini-loop detector
def has_mini_loop(mainboard, start_r, start_c, total_traces):
    prev = None
    curr = (start_r, start_c)
    steps = 0

    while True:
        r, c = curr
        trace = mainboard[r][c]
        if trace in ('.', '#'):
            return False

        moved = False
        for dr, dc in trace_steps[trace]:
            nxt = (r + dr, c + dc)
            if nxt == prev:
                continue
            prev = curr
            curr = nxt
            steps += 1
            moved = True
            break

        if not moved:
            return False

        if curr == (start_r, start_c):
            return steps < total_traces

def solve_mainboard(mainboard):
    mainboard = patch_mainboard(mainboard)
    if not mainboard:
        return None

    candidate_row, candidate_column, candidates = find_mrv_trace(mainboard)

    # Dead end: some '.' has 0 legal tiles
    if candidates == set():
        return None

    # No '.' left on the board -> verify single loop
    if candidate_row is None:
        return mainboard if check_single_loop(mainboard) else None

    for candidate in candidates:
        next_board = [row[:] for row in mainboard]
        next_board[candidate_row][candidate_column] = candidate

        # Prune immediately if this placement closes a premature mini-loop
        if has_mini_loop(next_board, candidate_row, candidate_column, total_traces):
            continue

        result = solve_mainboard(next_board)
        if result is not None:
            return result
    return None

solved_mainboard = solve_mainboard(mainboard)
total_print_time = time_to_print(solved_mainboard)
print("\nPart 2: Total print time:", total_print_time)