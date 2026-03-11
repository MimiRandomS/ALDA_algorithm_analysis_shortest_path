import heapq

"""
A* (A-Star) Search Algorithm for Shortest Path

Description:
    A* is an informed search algorithm that uses heuristics to guide the search.
    Combines actual cost (g) and estimated cost to goal (h) to find optimal paths efficiently.

Time Complexity: O(E log V) worst case
    - Worst case (poor heuristic, h=0): degrades to Dijkstra → O(E log V)
    - Best case (perfect heuristic): O(V) → goes straight to goal
    - Average case depends on heuristic quality

Space Complexity: O(V)
    - Open set (priority queue): O(V)
    - Closed set: O(V)
    - g_score and f_score dictionaries: O(V) each

Use Cases:
    - Pathfinding in games (navigation meshes)
    - Robot motion planning
    - GPS routing with estimated time
    - Puzzle solving (8-puzzle, Rubik's cube)

Heuristic Requirements:
    - Must be ADMISSIBLE: never overestimate actual cost
    - Should be CONSISTENT: h(n) ≤ cost(n, n') + h(n')
    - Common heuristics:
        * Manhattan distance (grid-based, 4-directional)
        * Euclidean distance (continuous space)
        * Diagonal distance (grid-based, 8-directional)

Graph Format:
    graph = {
        (0, 0): [((0, 1), 1), ((1, 0), 1)],  # (x,y): [((nx,ny), weight), ...]
        (0, 1): [((0, 0), 1), ((1, 1), 1.414)],
        ...
    }

Example:
    >>> def manhattan(n1, n2):
    ...     return abs(n1[0] - n2[0]) + abs(n1[1] - n2[1])
    >>> graph = {(0,0): [((1,0), 1), ((0,1), 1)], ...}
    >>> path = AStar(graph, (0, 0), (5, 5), manhattan)
    >>> print(path)
    [(0, 0), (1, 0), (2, 1), ..., (5, 5)]
"""

def rebuild_path(parent, end):
    """
    Reconstructs the path from start to end using parent pointers.

    Args:
        parent (dict): Dictionary mapping each node to its parent
        end: The destination node

    Returns:
        list: Path from start to end

    Time Complexity: O(V) worst case
    Space Complexity: O(V)
    """
    path, current = [], end
    while current is not None:                                               # O(V) worst case, loop in all nodes
                                                                             # O(1) best case, two nodes connected
        path.append(current)
        current = parent[current]
    return path[::-1]                                                        # O(V) loop in all nodes

def heuristic(node1, node2):
    """
    Manhattan distance heuristic for grid-based pathfinding.

    Args:
        node1 (tuple): (x, y) coordinates
        node2 (tuple): (x, y) coordinates

    Returns:
        float: Manhattan distance between nodes

    Note:
        This is ADMISSIBLE for 4-directional movement on a grid.
        For 8-directional, use Diagonal distance instead.
    """
    return abs(node1[0] - node2[0]) + abs(node1[1] - node2[1])

def AStar(graph, start, end, heuristic):
    """
    Finds shortest path using A* search with given heuristic.

    Args:
        graph (dict): Adjacency list {node: [(neighbor, weight), ...]}
        start: Starting node
        end: Destination node
        heuristic (function): h(node1, node2) → estimated cost

    Returns:
        list or None: Shortest path from start to end, or None if no path exists

    Time Complexity: O(E log V) worst case
        - Worst case (h=0 or poor heuristic): O(E log V) like Dijkstra
        - Best case (perfect heuristic): O(V)
        - Average case: depends on heuristic quality

    Space Complexity: O(V)
        - g_score, f_score, parent, open_set, closed_set

    Heuristic Requirements for Optimality:
        - ADMISSIBLE: h(n) ≤ actual_cost(n, goal) for all n
        - CONSISTENT: h(n) ≤ cost(n, n') + h(n') for all neighbors n'
    """
    g_score = {node: float("inf") for node in graph}                         # O(V) loop in all nodes
    f_score  = {node: float("inf") for node in graph}                        # O(V) loop in all nodes
    g_score[start], f_score[start], parent, open_set, closed_set, open_set_hash  = 0, heuristic(start, end), {start: None}, [(f_score[start], start)], set(), {start}

    while open_set:
                                                                             # the operations cost log V
        _, current = heapq.heappop(open_set)                                 # O(Log v) operation from a binary heap

        if current == end:
            return rebuild_path(parent, end)                                 # O(V) Big-O from rebuild patch

        closed_set.add(current)

        for neighbor, weight in graph[current]:                              # O(E) loop in all edges
            if neighbor in closed_set:
                continue

            tentative_g = g_score[current] + weight

            if tentative_g < g_score[neighbor]:
                parent[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = g_score[neighbor] + heuristic(neighbor, end)

                if neighbor not in open_set_hash:
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))
                    open_set_hash.add(neighbor)
    return None

                                                                             # O(E Log v) + O(V Log v) -> dominant term
                                                                             # time complexity -> O(E log V) worst case (when heuristic is poor/h=0, degrades to Dijkstra)
                                                                             #                 -> O(V) best case (with perfect heuristic)
                                                                             # Heuristic must be admissible (never overestimate) for optimality
                                                                             # Space Complexity -> O(V) dist, matrix_next...