import heapq
import time
import random
from typing import Dict, List, Tuple, Callable


# ============================================================
#  WEIGHTED GRID CLASS
# ============================================================

class WeightedGrid:
    """
    A weighted grid where each cell has a traversal cost.
    Supports neighbors and boundary checks.
    """
    def __init__(self, width: int, height: int, min_w=1, max_w=9):
        self.width = width
        self.height = height
        self.grid = [
            [random.randint(min_w, max_w) for _ in range(width)]
            for _ in range(height)
        ]

    def in_bounds(self, node: Tuple[int, int]) -> bool:
        x, y = node
        return 0 <= x < self.width and 0 <= y < self.height

    def neighbors(self, node: Tuple[int, int]):
        """Return the 4-directional neighbors."""
        x, y = node
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        for dx, dy in directions:
            nxt = (x + dx, y + dy)
            if self.in_bounds(nxt):
                yield nxt

    def cost(self, node: Tuple[int, int]):
        """Return movement cost for a given node."""
        x, y = node
        return self.grid[y][x]

    def display(self):
        for row in self.grid:
            print(" ".join(f"{c:2d}" for c in row))


# ============================================================
#  BFS – BASELINE (UNIFORM COST, NO HEURISTICS)
# ============================================================

def bfs(grid: WeightedGrid, start: Tuple[int,int], goal: Tuple[int,int]):
    """
    BFS treats all moves as cost 1, so it does NOT find the optimal cost path
    on weighted grids — but is required as a baseline for comparison.
    """
    from collections import deque

    queue = deque([start])
    came_from = {start: None}
    nodes_expanded = 0

    t0 = time.time()

    while queue:
        current = queue.popleft()
        nodes_expanded += 1

        if current == goal:
            break

        for nxt in grid.neighbors(current):
            if nxt not in came_from:
                came_from[nxt] = current
                queue.append(nxt)

    time_elapsed = time.time() - t0

    # reconstruct path
    if goal not in came_from:
        return [], float("inf"), nodes_expanded, time_elapsed

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = came_from[cur]
    path.reverse()

    # BFS path cost = sum(weights along path)
    path_cost = sum(grid.cost(p) for p in path)

    return path, path_cost, nodes_expanded, time_elapsed


# ============================================================
#  A* SEARCH IMPLEMENTATION
# ============================================================

def astar(
    grid: WeightedGrid,
    start: Tuple[int,int],
    goal: Tuple[int,int],
    heuristic: Callable[[Tuple[int,int], Tuple[int,int]], float]
):
    """
    Standard A* using a priority queue.
    Supports any admissible heuristic.
    """
    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from: Dict = {start: None}
    g_score: Dict = {start: 0}

    nodes_expanded = 0
    t0 = time.time()

    while open_set:
        _, current = heapq.heappop(open_set)
        nodes_expanded += 1

        if current == goal:
            break

        for nxt in grid.neighbors(current):
            new_cost = g_score[current] + grid.cost(nxt)

            if nxt not in g_score or new_cost < g_score[nxt]:
                g_score[nxt] = new_cost
                f_score = new_cost + heuristic(nxt, goal)
                heapq.heappush(open_set, (f_score, nxt))
                came_from[nxt] = current

    time_elapsed = time.time() - t0

    if goal not in came_from:
        return [], float("inf"), nodes_expanded, time_elapsed

    # reconstruct path
    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = came_from[cur]
    path.reverse()

    return path, g_score[goal], nodes_expanded, time_elapsed


# ============================================================
#  HEURISTICS
# ============================================================

def manhattan(node: Tuple[int,int], goal: Tuple[int,int]):
    """Standard admissible Manhattan heuristic."""
    x1, y1 = node
    x2, y2 = goal
    return abs(x1 - x2) + abs(y1 - y2)


def custom_weighted(node: Tuple[int,int], goal: Tuple[int,int]):
    """
    A custom heuristic that scales Manhattan distance.
    To remain admissible, scale factor must not exceed min grid weight.
    Here we assume weight range 1–9 → factor ≤ 1.
    """
    x1, y1 = node
    x2, y2 = goal
    base = abs(x1 - x2) + abs(y1 - y2)
    return 0.75 * base   # admissible and more optimistic


# ============================================================
#  EXPERIMENT: RUN BFS, A*, A* WITH CUSTOM H
# ============================================================

def run_experiment():
    print("Generating 100x100 weighted grid...\n")
    grid = WeightedGrid(100, 100, 1, 9)

    start = (0, 0)
    goal = (99, 99)

    print("Running BFS...")
    bfs_res = bfs(grid, start, goal)

    print("Running A* (Manhattan)...")
    a1_res = astar(grid, start, goal, manhattan)

    print("Running A* (Custom Weighted)...")
    a2_res = astar(grid, start, goal, custom_weighted)

    # unpack
    bfs_nodes, bfs_cost, bfs_time = bfs_res[2], bfs_res[1], bfs_res[3]
    a1_nodes, a1_cost, a1_time = a1_res[2], a1_res[1], a1_res[3]
    a2_nodes, a2_cost, a2_time = a2_res[2], a2_res[1], a2_res[3]

    print("\n=== PERFORMANCE SUMMARY ===")
    print(f"{'Method':<22}{'Nodes Expanded':<15}{'Path Cost':<15}{'Time (s)'}")
    print("-" * 65)

    print(f"{'BFS':<22}{bfs_nodes:<15}{bfs_cost:<15}{bfs_time:.4f}")
    print(f"{'A* Manhattan':<22}{a1_nodes:<15}{a1_cost:<15}{a1_time:.4f}")
    print(f"{'A* Custom H':<22}{a2_nodes:<15}{a2_cost:<15}{a2_time:.4f}")

    return {
        "BFS": bfs_res,
        "A*_Manhattan": a1_res,
        "A*_Custom": a2_res
    }


# ============================================================
#  MAIN ENTRY POINT
# ============================================================

if __name__ == "__main__":
    run_experiment()
