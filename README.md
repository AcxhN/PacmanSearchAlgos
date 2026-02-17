# CS188 Project 1 – Pacman Search Algorithms (UC Berkeley)

This repository contains my work for **UC Berkeley CS188 (Intro to AI), Project 1: Search**.
In this project, I implemented core AI search algorithms and applied them to Pacman pathfinding tasks.

## What I learned
- How classic search algorithms behave in practice (not just on paper)
- Tradeoffs between **DFS**, **BFS**, **Uniform Cost Search (UCS)**, and **A\*** in terms of optimality and performance
- How to design **state representations** for more complex problems (e.g., visiting multiple corners, collecting all food)
- How to write **admissible/consistent heuristics** to reduce node expansions while preserving correctness
- Using an autograder to validate algorithm correctness and performance

## Key features implemented
- Generic search algorithms: **DFS**, **BFS**, **UCS**, and **A\*** (graph search)
- Search-based Pacman agents and problems:
  - Corner visiting problem + heuristic
  - Food search heuristic
  - Greedy “closest dot” agent using BFS

## How to run
Run Pacman examples:
   ```bash
   python pacman.py -l tinyMaze -p SearchAgent
   python pacman.py -l mediumMaze -p SearchAgent -a fn=bfs
   python pacman.py -l bigMaze -p SearchAgent -a fn=ucs
   python pacman.py -l bigMaze -p SearchAgent -a fn=astar,heuristic=manhattanHeuristic
```