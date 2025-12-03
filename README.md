# Advanced-Implementation-of-the-A-Pathfinding-Algorithm-with-Custom-Heuristics
This project implements an advanced pathfinding system using the A* algorithm on a weighted 100×100 grid.
It includes:

A fully functional weighted grid environment

Breadth-First Search (BFS) baseline

A* implementation with:

Manhattan heuristic

Custom-weighted heuristic

Performance evaluation:

Nodes expanded

Path cost

Execution time

This project demonstrates how heuristic design influences A* performance on weighted terrain.
Generating 100x100 weighted grid...

Running BFS...
Running A* (Manhattan)...
Running A* (Custom Weighted)...
Project Overview

Pathfinding on weighted grids is essential in:

Robotics navigation

Game AI movement

Mapping & routing systems

This project investigates how different heuristics affect the efficiency of A* versus BFS on large weighted maps.

🧩 Features
✔ WeightedGrid class

Creates a 2D grid with random weights (1–9) and provides neighbor/ cost functions.

✔ BFS Implementation

Used as a baseline.
Returns:

Path

Total weighted path cost

Number of nodes expanded

Runtime

✔ A* Implementation

Uses:

Priority queue

g(n) = true cost

f(n) = g(n) + h(n)

✔ Two heuristics included

Manhattan Distance

Custom Weighted Manhattan (admissible)

=== PERFORMANCE SUMMARY ===
Method                Nodes Expanded Path Cost      Time (s)
-----------------------------------------------------------------
BFS                   10000          993            0.0111
A* Manhattan          10362          588            0.0289
A* Custom H           10362          588            0.0309

Results Interpretation
BFS

Explores most of the grid

Fast but not optimal on weighted maps

Highest path cost

A* Manhattan

Produces optimal path

Reduces cost significantly

Expands many nodes due to random weights

A* Custom Heuristic

Also optimal

Slight performance differences

Because the grid uses random weights, A* may expand slightly more nodes than BFS — this is normal.
