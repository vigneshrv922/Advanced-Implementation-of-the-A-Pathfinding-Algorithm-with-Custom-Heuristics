import heapq
import math
import random
import time
from collections import deque
from tabulate import tabulate # External library for clean tables (pip install tabulate)

# --- 1. NODE CLASS (Task 1: Object-oriented framework) ---

class Node:
    """A node class for A* Pathfinding."""
    
    def __init__(self, parent=None, position=None, cost=1):
        self.parent = parent
        self.position = position
        self.step_cost = cost # Cost to move into this node (for terrain)

        self.g = 0  # Cost from start to current node
        self.h = 0  # Estimated cost from current node to end node (Heuristic)
        self.f = 0  # Total cost (f = g + h)

    def __eq__(self, other):
        return self.position == other.position

    def __lt__(self, other):
        # Comparison based on f-cost, necessary for heapq
        return self.f < other.f

    def __hash__(self):
        return hash(self.position)

# --- 2. ADMISSIBLE HEURISTIC FUNCTIONS (Task 2) ---

def manhattan_distance(node_pos, target_pos):
    """Calculates the Manhattan distance heuristic (Admissible)."""
    dx = abs(node_pos[0] - target_pos[0])
    dy = abs(node_pos[1] - target_pos[1])
    return dx + dy

def euclidean_distance(node_pos, target_pos):
    """Calculates the Euclidean distance heuristic (Admissible)."""
    dx = abs(node_pos[0] - target_pos[0])
    dy = abs(node_pos[1] - target_pos[1])
    return math.sqrt(dx**2 + dy**2)

# --- 3. MAP GENERATOR (Task 3) ---

def generate_map(size, obstacle_density):
    """
    Generates a square grid map with varying terrain costs.
    0: Standard terrain (cost 1)
    1: Obstacle (impassable)
    2: Difficult terrain (cost 5)
    """
    grid = [[0] * size for _ in range(size)]
    
    # Place obstacles
    num_obstacles = int(size * size * obstacle_density)
    for _ in range(num_obstacles):
        r, c = random.randint(0, size - 1), random.randint(0, size - 1)
        grid[r][c] = 1 # Mark as impassable obstacle

    # Place difficult terrain (cost 5)
    num_difficult = int(size * size * 0.1) # 10% difficult terrain
    for _ in range(num_difficult):
        r, c = random.randint(0, size - 1), random.randint(0, size - 1)
        if grid[r][c] == 0:
            grid[r][c] = 2 # Mark as difficult terrain
    
    # Ensure start (0,0) and end (size-1, size-1) are pathable (cost 0 or 2)
    grid[0][0] = 0
    grid[size - 1][size - 1] = 0
    
    return grid

def find_valid_start_end(grid):
    """Helper to ensure a valid path exists (using BFS)."""
    size = len(grid)
    start = (0, 0)
    end = (size - 1, size - 1)
    
    if grid[start[0]][start[1]] == 1 or grid[end[0]][end[1]] == 1:
        return False

    queue = deque([start])
    visited = {start}
    
    while queue:
        r, c = queue.popleft()
        if (r, c) == end:
            return True

        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr, nc = r + dr, c + dc
            if (0 <= nr < size and 
                0 <= nc < size and 
                grid[nr][nc] != 1 and 
                (nr, nc) not in visited):
                visited.add((nr, nc))
                queue.append((nr, nc))
    
    return False

# --- 4. A* ALGORITHM CORE ---

def astar(grid, start, end, heuristic_func):
    """
    The main A* search function.
    Returns: (path_length, nodes_expanded, total_cost, path)
    """
    rows, cols = len(grid), len(grid[0])
    
    # Cost lookup table for terrain: 0=Standard (1), 2=Difficult (5)
    # 1=Obstacle (handled separately)
    terrain_costs = {0: 1, 2: 5} 

    start_node = Node(None, start, terrain_costs.get(grid[start[0]][start[1]], 1))
    end_node = Node(None, end)

    open_list = [start_node] 
    # Hash Map for visited nodes (closed_set for Task 1, used for fast lookup)
    closed_set = set() 
    nodes_expanded = 0

    while open_list:
        start_time = time.perf_counter() # Start time measurement
        current_node = heapq.heappop(open_list)
        end_time = time.perf_counter() # End time measurement
        
        # Add to closed set (using position for fast lookup)
        closed_set.add(current_node.position)
        nodes_expanded += 1

        # Goal Check
        if current_node.position == end:
            path = []
            current = current_node
            while current is not None:
                path.append(current.position)
                current = current.parent
            
            # Calculate path length and total cost
            path_length = len(path) - 1
            total_cost = current_node.g
            
            return path_length, nodes_expanded, total_cost, path[::-1]

        # Generate neighbors (4-directional movement for simplicity on a complex map)
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            neighbor_pos = (current_node.position[0] + dr, current_node.position[1] + dc)

            # Check boundaries
            if not (0 <= neighbor_pos[0] < rows and 0 <= neighbor_pos[1] < cols):
                continue

            # Check for obstacle (value 1)
            if grid[neighbor_pos[0]][neighbor_pos[1]] == 1:
                continue

            # Check if visited (in closed set)
            if neighbor_pos in closed_set:
                continue

            # Get the cost of moving into the neighbor's cell
            move_cost = terrain_costs.get(grid[neighbor_pos[0]][neighbor_pos[1]], 1)
            
            # Create neighbor node
            neighbor_node = Node(current_node, neighbor_pos, move_cost)
            
            # Calculate new costs
            new_g = current_node.g + neighbor_node.step_cost
            new_h = heuristic_func(neighbor_pos, end)
            new_f = new_g + new_h

            # Check if a node with this position is already in the open list
            is_in_open = False
            for open_node in open_list:
                if neighbor_node == open_node:
                    is_in_open = True
                    # If this path is worse, skip it
                    if new_g >= open_node.g:
                        break
                    # If this path is better, update the existing node (re-heapify usually required, but a simpler path is to push the better node)
                    open_node.g = new_g
                    open_node.f = new_f
                    open_node.parent = current_node
                    heapq.heapify(open_list)
                    break
            
            if not is_in_open:
                neighbor_node.g = new_g
                neighbor_node.h = new_h
                neighbor_node.f = new_f
                heapq.heappush(open_list, neighbor_node) 

    # Path not found
    return 0, nodes_expanded, 0, None

# --- 5. BENCHMARKING AND REPORTING (Task 4) ---

def run_benchmarks(num_maps=5):
    """
    Conducts systematic benchmarking across multiple maps.
    Generates data for the tabular summary.
    """
    results = []
    map_configs = [
        (20, 0.1),  # Small, Low Obstacles
        (20, 0.3),  # Small, High Obstacles
        (50, 0.1),  # Medium, Low Obstacles
        (50, 0.3),  # Medium, High Obstacles
        (100, 0.2) # Large, Medium Obstacles
    ]
    
    print(f"Starting systematic benchmarking on {len(map_configs)} map configurations...")
    
    for i, (size, density) in enumerate(map_configs):
        # 1. Generate a valid map
        while True:
            map_data = generate_map(size, density)
            if find_valid_start_end(map_data):
                break
        
        start_pos = (0, 0)
        end_pos = (size - 1, size - 1)
        
        # 2. Run both heuristics and record metrics
        for name, heuristic in [("Manhattan", manhattan_distance), ("Euclidean", euclidean_distance)]:
            start_time = time.perf_counter()
            path_len, expanded, total_cost, path = astar(map_data, start_pos, end_pos, heuristic)
            end_time = time.perf_counter()
            exec_time = end_time - start_time

            row = {
                "Map Config": f"Map {i+1} ({size}x{size}, {int(density*100)}% Obs)",
                "Heuristic": name,
                "Nodes Expanded": expanded,
                "Execution Time (s)": exec_time,
                "Path Length": path_len,
                "Total Path Cost": total_cost,
                "Found Path": "Yes" if path else "No"
            }
            results.append(row)
            print(f"  -> Completed Map {i+1} with {name}. Nodes: {expanded}")

    return results

def create_tabular_summary(benchmark_results):
    """
    Creates the required tabular summary (Deliverable 3).
    """
    # Restructure data for the required format (comparing two heuristics side-by-side)
    table_data = []
    
    # Group results by map configuration
    map_groups = {}
    for result in benchmark_results:
        config = result["Map Config"]
        if config not in map_groups:
            map_groups[config] = {}
        map_groups[config][result["Heuristic"]] = result
        
    for config, data in map_groups.items():
        manhattan = data.get("Manhattan", {})
        euclidean = data.get("Euclidean", {})
        
        row = [
            config,
            # Manhattan Metrics
            manhattan.get("Nodes Expanded", "N/A"),
            f"{manhattan.get('Execution Time (s)', 0):.6f}",
            manhattan.get("Total Path Cost", "N/A"),
            # Euclidean Metrics
            euclidean.get("Nodes Expanded", "N/A"),
            f"{euclidean.get('Execution Time (s)', 0):.6f}",
            euclidean.get("Total Path Cost", "N/A")
        ]
        table_data.append(row)

    headers = [
        "Map Configuration",
        "H1 (Manhattan) Nodes Expanded", 
        "H1 (Manhattan) Time (s)", 
        "H1 (Manhattan) Cost",
        "H2 (Euclidean) Nodes Expanded", 
        "H2 (Euclidean) Time (s)",
        "H2 (Euclidean) Cost"
    ]
    
    print("\n" + "="*80)
    print("### 📊 Tabular Summary of Benchmarking Results (Deliverable 3)")
    print("="*80)
    # Using the tabulate library for a clean output
    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid"))
    print("\n" + "="*80)

# --- EXECUTION ---

if __name__ == "__main__":
    # Ensure you have 'tabulate' installed: pip install tabulate
    
    # Task 4: Conduct Systematic Benchmarking
    benchmark_data = run_benchmarks()
    
    # Task 3: Create Tabular Summary
    create_tabular_summary(benchmark_data)
    
    # Task 5: Analysis (This output must be written manually based on the table)
    print("\n### 📝 Analysis and Justification (Deliverable 4)")
    print("-" * 50)
    print("Based on the data above, you would perform the final analysis.")
    print("\n**Key points to discuss in your final submission:**")
    print("* **Path Cost:** Since both heuristics are admissible, the path cost (Total Path Cost) should be identical for both (as A* guarantees optimality). If they differ, check your cost calculation or if one path failed.")
    print("* **Speed/Nodes Expanded (The Trade-off):**")
    print("    * **Manhattan (H1):** This heuristic is generally 'more informed' (closer to the true cost) on a grid with non-diagonal movement and simple terrain. It should expand **fewer nodes** than Euclidean.")
    print("    * **Euclidean (H2):** This heuristic is 'less informed' (less accurate for grid movement) and tends to **over-explore** non-optimal directions, resulting in **more nodes expanded** and potentially **higher execution time**.")
    print("* **Conclusion:** Justify which heuristic provides the **best trade-off**. Usually, the **Manhattan** distance is the most efficient and accurate admissible heuristic for standard 4-directional grid pathfinding, offering the best speed (fewer nodes expanded) for the same optimal result (cost).")
    print("-" * 50)
