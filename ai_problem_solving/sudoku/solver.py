import time

def is_valid(grid, r, c, val):
    """Checks if assigning val to grid[r][c] is valid under Sudoku constraints."""
    # Check row
    if val in grid[r]:
        return False
        
    # Check column
    for i in range(9):
        if grid[i][c] == val:
            return False
            
    # Check 3x3 subgrid
    start_r, start_c = 3 * (r // 3), 3 * (c // 3)
    for i in range(3):
        for j in range(3):
            if grid[start_r + i][start_c + j] == val:
                return False
                
    return True

def get_possible_values(grid, r, c):
    """Returns a list of valid values for a given empty cell."""
    valid_vals = []
    for val in range(1, 10):
        if is_valid(grid, r, c, val):
            valid_vals.append(val)
    return valid_vals

def find_empty_cell(grid, mrv=False):
    """
    Finds an empty cell.
    If mrv (Minimum Remaining Values) is True, returns the cell with the fewest valid options.
    Otherwise, returns the first empty cell found.
    """
    if not mrv:
        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0:
                    return (r, c)
        return None
        
    # MRV Heuristic
    best_cell = None
    min_options = 10
    
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                options = len(get_possible_values(grid, r, c))
                if options < min_options:
                    min_options = options
                    best_cell = (r, c)
                    if min_options == 1:
                        return best_cell # Can't do better than 1 option
    return best_cell

def solve_sudoku_recursive(grid, stats, mrv=False):
    """
    Recursive backtracking solver.
    Modifies grid in place.
    Updates stats dictionary.
    """
    stats['recursive_calls'] += 1
    
    empty_cell = find_empty_cell(grid, mrv)
    if not empty_cell:
        return True # Puzzle solved
        
    r, c = empty_cell
    
    for val in range(1, 10):
        if is_valid(grid, r, c, val):
            grid[r][c] = val
            
            if solve_sudoku_recursive(grid, stats, mrv):
                return True
                
            # Backtrack
            grid[r][c] = 0
            stats['backtracks'] += 1
            
    return False

def solve_sudoku(grid, mrv=False):
    """
    Wrapper function to solve the Sudoku puzzle and return stats.
    """
    stats = {
        'recursive_calls': 0,
        'backtracks': 0,
        'solved': False,
        'execution_time': 0.0
    }
    
    start_time = time.time()
    solved = solve_sudoku_recursive(grid, stats, mrv)
    stats['execution_time'] = time.time() - start_time
    stats['solved'] = solved
    
    return grid, stats
