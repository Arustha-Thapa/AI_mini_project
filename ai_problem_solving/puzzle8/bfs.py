import time
from collections import deque
from .puzzle_utils import GOAL_STATE, get_neighbors

def solve_bfs(start_state):
    """
    Solves the 8-puzzle using Breadth-First Search.
    Returns (path, states_explored, execution_time)
    where path is a list of (state, action) tuples.
    """
    start_time = time.time()
    
    if start_state == GOAL_STATE:
        return [(start_state, "Initial")], 0, time.time() - start_time
        
    queue = deque([start_state])
    visited = {start_state}
    parent = {start_state: (None, "Initial")}
    states_explored = 0
    
    found_goal = False
    
    while queue:
        current_state = queue.popleft()
        states_explored += 1
        
        if current_state == GOAL_STATE:
            found_goal = True
            break
            
        for next_state, action in get_neighbors(current_state):
            if next_state not in visited:
                visited.add(next_state)
                parent[next_state] = (current_state, action)
                queue.append(next_state)
                
    execution_time = time.time() - start_time
    
    if not found_goal:
        return None, states_explored, execution_time
        
    # Reconstruct path
    path = []
    curr = GOAL_STATE
    while curr is not None:
        curr_parent, action = parent[curr]
        path.append((curr, action))
        curr = curr_parent
    path.reverse()
    
    return path, states_explored, execution_time
