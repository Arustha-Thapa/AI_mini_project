import streamlit as st
import numpy as np

# Import Sudoku
from sudoku.sudoku_utils import get_predefined_sudoku, get_random_sudoku, copy_grid
from sudoku.solver import solve_sudoku

# Import 8-Puzzle
from puzzle8.puzzle_utils import get_predefined_puzzle, get_random_puzzle, GOAL_STATE
from puzzle8.bfs import solve_bfs as puzzle_solve_bfs
from puzzle8.dfs import solve_dfs as puzzle_solve_dfs

st.set_page_config(page_title="AI Problem Solving Playground", layout="wide")

st.title("AI Problem Solving Playground")
st.subheader("An Interactive Demonstration of Classical AI Search and Constraint Satisfaction")

# Initialize Session States
if 'sudoku_grid' not in st.session_state:
    st.session_state.sudoku_grid = get_predefined_sudoku()
if 'puzzle_state' not in st.session_state:
    st.session_state.puzzle_state = get_predefined_puzzle()

# Navigation
page = st.sidebar.radio("Navigation", ["About / Algorithms", "🔢 Sudoku Solver", "🧩 8-Puzzle Solver"])

def render_sudoku(grid):
    html = "<div style='display: grid; grid-template-columns: repeat(9, 40px); gap: 2px; background-color: black; padding: 2px; width: fit-content;'>"
    for r in range(9):
        for c in range(9):
            val = grid[r][c]
            text = str(val) if val != 0 else ""
            
            # Thicker borders for 3x3
            mb = "2px" if r % 3 == 2 and r != 8 else "0px"
            mr = "2px" if c % 3 == 2 and c != 8 else "0px"
            
            html += f"<div style='width: 40px; height: 40px; background-color: white; color: black; margin-bottom: {mb}; margin-right: {mr}; display: flex; align-items: center; justify-content: center; font-size: 20px; font-weight: bold;'>{text}</div>"
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)

def render_puzzle_state(state, step_text=""):
    st.markdown(f"**{step_text}**")
    html = "<div style='display: grid; grid-template-columns: repeat(3, 50px); gap: 5px;'>"
    for i in range(9):
        val = state[i]
        bg_color = "#2196F3" if val != 0 else "#eee"
        color = "white" if val != 0 else "#eee"
        text = str(val) if val != 0 else ""
        html += f"<div style='width: 50px; height: 50px; background-color: {bg_color}; color: {color}; border-radius: 5px; display: flex; align-items: center; justify-content: center; font-size: 24px; font-weight: bold;'>{text}</div>"
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)

if page == "About / Algorithms":
    st.header("About")
    st.write("This is a demonstration of classical AI problem-solving techniques.")
    
    st.subheader("Algorithms")
    st.markdown("""
    | Algorithm | Data Structure | Complete? | Finds Shortest Path? |
    | :--- | :--- | :--- | :--- |
    | **BFS** | Queue | Yes | Yes |
    | **DFS** | Stack/Recursion | Yes* | No |
    
    *DFS is complete in finite state spaces with visited state tracking to prevent infinite loops.*
    """)
    
    st.markdown("""
    ### Breadth-First Search (BFS)
    Explores all nodes at the present depth before moving on to nodes at the next depth level. Useful for finding the shortest path in unweighted graphs.
    
    ### Depth-First Search (DFS)
    Explores as far as possible along each branch before backtracking. It uses less memory than BFS but does not guarantee the shortest path.
    
    ### Constraint Satisfaction Problem (CSP) & Backtracking
    Used for Sudoku. 
    - **Variables**: Empty cells.
    - **Domains**: Numbers 1-9.
    - **Constraints**: No duplicates in row, col, or 3x3 grid.
    Backtracking systematically searches for a solution, abandoning paths (backtracking) when a constraint is violated.
    """)

elif page == "🔢 Sudoku Solver":
    st.header("Sudoku Solver (CSP)")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Controls")
        if st.button("Load Predefined Puzzle", key="sudoku_load"):
            st.session_state.sudoku_grid = get_predefined_sudoku()
            st.session_state.sudoku_result = None
        if st.button("Random Puzzle", key="sudoku_random"):
            st.session_state.sudoku_grid = get_random_sudoku()
            st.session_state.sudoku_result = None
            
        use_mrv = st.checkbox("Use MRV Heuristic", value=True, help="Minimum Remaining Values: choose the empty cell with the fewest legal values.")
        
        if st.button("Solve", key="sudoku_solve"):
            grid_to_solve = copy_grid(st.session_state.sudoku_grid)
            solved_grid, stats = solve_sudoku(grid_to_solve, mrv=use_mrv)
            st.session_state.sudoku_result = (solved_grid, stats)
            
    with col2:
        if 'sudoku_result' in st.session_state and st.session_state.sudoku_result:
            solved_grid, stats = st.session_state.sudoku_result
            st.write(f"**Puzzle solved:** {'Yes' if stats['solved'] else 'No'}")
            st.write(f"**Recursive calls:** {stats['recursive_calls']}")
            st.write(f"**Backtracks:** {stats['backtracks']}")
            st.write(f"**Execution time:** {stats['execution_time']:.5f} seconds")
            
            st.subheader("Result")
            render_sudoku(solved_grid)
        else:
            st.subheader("Current Puzzle")
            render_sudoku(st.session_state.sudoku_grid)

elif page == "🧩 8-Puzzle Solver":
    st.header("8-Puzzle Solver")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Controls")
        if st.button("Load Predefined Puzzle", key="puzzle_load"):
            st.session_state.puzzle_state = get_predefined_puzzle()
            st.session_state.puzzle_result = None
        if st.button("Random Solvable Puzzle", key="puzzle_random"):
            st.session_state.puzzle_state = get_random_puzzle()
            st.session_state.puzzle_result = None
            
        algo = st.radio("Algorithm", ["BFS", "DFS"], key="puzzle_algo")
        
        if st.button("Solve", key="puzzle_solve"):
            if algo == "BFS":
                path, explored, time_taken = puzzle_solve_bfs(st.session_state.puzzle_state)
            else:
                path, explored, time_taken = puzzle_solve_dfs(st.session_state.puzzle_state)
            st.session_state.puzzle_result = (path, explored, time_taken, algo)
            
    with col2:
        if 'puzzle_result' in st.session_state and st.session_state.puzzle_result:
            path, explored, time_taken, used_algo = st.session_state.puzzle_result
            st.write(f"**Algorithm:** {used_algo}")
            if path:
                st.write(f"**Solution found:** Yes")
                st.write(f"**Solution depth:** {len(path) - 1}")
            else:
                st.write("**Solution found:** No")
            st.write(f"**States explored:** {explored}")
            st.write(f"**Execution time:** {time_taken:.5f} seconds")
            
            if path:
                st.subheader("Solution Steps")
                # Show up to 10 steps to avoid massive UI freeze, or show all if small
                max_display = min(20, len(path))
                for i in range(max_display):
                    state, action = path[i]
                    render_puzzle_state(state, f"Step {i} — {action}")
                if len(path) > 20:
                    st.write("... (skipped intermediate steps for UI performance) ...")
                    state, action = path[-1]
                    render_puzzle_state(state, f"Step {len(path)-1} — {action} (Goal)")
        else:
            st.subheader("Current State")
            render_puzzle_state(st.session_state.puzzle_state, "Initial State")
