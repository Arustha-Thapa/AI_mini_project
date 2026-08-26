# AI Problem Solving Playground

## Problem Statement
The goal of this project is to create an interactive web-based playground that demonstrates classical Artificial Intelligence search and constraint satisfaction algorithms visually.

## Objectives
- Implement Breadth-First Search (BFS) and Depth-First Search (DFS) for solving an 8-Puzzle.
- Formulate Sudoku as a Constraint Satisfaction Problem (CSP) and solve it using backtracking.
- Provide an intuitive, easy-to-use Streamlit dashboard for a university project.

## Technologies Used
- Python 3
- Streamlit (for the UI)
- Standard Python Libraries (`collections`, `copy`, `random`, `time`)

## AI Concepts Used
- **State-Space Search**: Viewing a problem as a set of states (e.g., 8-Puzzle board arrangements) and exploring paths between them.
- **BFS (Breadth-First Search)**: Explores all neighboring states before moving deeper. Guarantees the shortest path in unweighted spaces.
- **DFS (Depth-First Search)**: Explores deep into a branch before backtracking. Uses a stack and does not guarantee the shortest path.
- **CSP (Constraint Satisfaction Problem)**: Represented by Variables, Domains, and Constraints.
- **Backtracking**: A systematic search technique for CSPs that abandons a path as soon as it determines it cannot lead to a valid solution.
- **MRV (Minimum Remaining Values)**: A heuristic for CSPs that selects the variable with the fewest valid options left to assign, significantly speeding up backtracking.

## Project Architecture

## Installation & How to Run
1. Install requirements:

```sh
   pip install -r requirements.txt
```

2. Run the application:

```sh
   streamlit run app.py
```

## Limitations
- UI only shows up to 20 steps of the 8-puzzle to maintain rendering performance in Streamlit.
- DFS on the 8-puzzle is artificially capped to prevent unbounded memory growth if it wanders deeply into the state space.

## Future Improvements
- Implement A* search with heuristics for the 8-puzzle.
- Add step-by-step animation of algorithms.

