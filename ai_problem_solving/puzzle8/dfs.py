import time
from .puzzle_utils import GOAL_STATE, get_neighbors

def solve_dfs(start_state, max_depth=50000):
    """
    Solves the 8-puzzle using Depth-First Search.
    Returns (path, states_explored, execution_time)
    We cap max_depth to avoid blowing up memory or taking too long.
    """
    start_time = time.time()
    
    if start_state == GOAL_STATE:
        return [(start_state, "Initial")], 0, time.time() - start_time
        
    stack = [start_state]
    visited = {start_state}
    parent = {start_state: (None, "Initial")}
    states_explored = 0
    
    found_goal = False
    
    while stack and states_explored < max_depth:
        current_state = stack.pop()
        states_explored += 1
        
        if current_state == GOAL_STATE:
            found_goal = True
            break
            
        # Get neighbors (reverse to explore in standard order if needed, but any order is fine)
        for next_state, action in get_neighbors(current_state):
            if next_state not in visited:
                visited.add(next_state)
                parent[next_state] = (current_state, action)
                stack.append(next_state)
                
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
