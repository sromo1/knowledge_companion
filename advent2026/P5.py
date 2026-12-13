input_seq = "[*8] [oct] [0->9] [*7] [/2] [1->9] [bksp] [3] [2]"

input_seq = input_seq.replace('[', '').replace(']', '').split(" ")
print(input_seq)


import numpy as np
from collections import deque


max_button_presses_allowed = np.inf
starting_number = 0

def operate(starting_number:int, button: str) -> int:
    
    previous_number = starting_number

    if button == 'oct':
        starting_number = int(oct(starting_number)[2:])
    elif button == 'bksp':
        if len(str(starting_number)) == 1:
            starting_number = 0
        else:
            starting_number = int(str(starting_number)[:-1])
    elif '->' in button:
        starting_number = int(str(starting_number).replace(button[0], button[-1]))
    elif '*' in button:
        starting_number = starting_number * int(button[-1])
    elif '/' in button:
        starting_number = starting_number // int(button[-1])
    else:
        starting_number = int(str(starting_number) + button)

    # If a button operation returns more than 4 digits, then button does nothing
    if len(str(starting_number)) > 4:
        starting_number = previous_number

    return starting_number


visited = set([starting_number])
queue = deque([starting_number])
n_buttons_pressed = 0

while queue and n_buttons_pressed <= max_button_presses_allowed:

    current = queue.popleft()

    neighbors = []
    for button in input_seq:
        neighbors.append(operate(current, button))

    for nxt in neighbors:
        if nxt not in visited:
            visited.add(nxt)
            queue.append(nxt)

    n_buttons_pressed += 1

print(sum(list(visited)))