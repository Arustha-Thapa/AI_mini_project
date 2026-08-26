import random

GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def get_predefined_puzzle():
    """Returns a simple predefined 8-puzzle state."""
    return (1, 2, 3, 4, 0, 6, 7, 5, 8)

def count_inversions(state):
    """Counts inversions in the state to determine if it is solvable."""
    inversions = 0
    state_list = [x for x in state if x != 0]
    for i in range(len(state_list)):
        for j in range(i + 1, len(state_list)):
            if state_list[i] > state_list[j]:
                inversions += 1
    return inversions

def is_solvable(state):
    """An 8-puzzle is solvable if the number of inversions is even."""
    return count_inversions(state) % 2 == 0

def get_random_puzzle():
    """Generates a random solvable 8-puzzle state."""
    state = list(range(9))
    random.shuffle(state)
    while not is_solvable(state) or tuple(state) == GOAL_STATE:
        random.shuffle(state)
    return tuple(state)

def get_neighbors(state):
    """
    Returns a list of valid neighboring states and the action taken to reach them.
    Format: [(new_state, "Action"), ...]
    """
    neighbors = []
    zero_idx = state.index(0)
    row, col = zero_idx // 3, zero_idx % 3
    
    # Moves the *empty space* (0)
    moves = {
        'Move Up': (-1, 0),
        'Move Down': (1, 0),
        'Move Left': (0, -1),
        'Move Right': (0, 1)
    }
    
    for action, (dr, dc) in moves.items():
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_idx = new_row * 3 + new_col
            new_state = list(state)
            # Swap
            new_state[zero_idx], new_state[new_idx] = new_state[new_idx], new_state[zero_idx]
            neighbors.append((tuple(new_state), action))
            
    return neighbors
