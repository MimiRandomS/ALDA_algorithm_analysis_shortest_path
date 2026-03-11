"""
Bellman-Ford Algorithm for Shortest Path

Description:
    Bellman-Ford finds shortest paths in weighted graphs, including those with negative weights.
    It can also detect negative cycles. Uses edge relaxation V-1 times.

Time Complexity: O(V * E)
    - V: number of vertices
    - E: number of edges
    - Relaxes all edges V-1 times

Space Complexity: O(V)
    - Distance dictionary: O(V)
    - Parent dictionary: O(V)

Use Cases:
    - Graphs with negative edge weights
    - Currency arbitrage detection (negative cycles)
    - Routing with cost adjustments
    - When negative cycles must be detected

Graph Format:
    graph = {
        "nodes": [0, 1, 2, 3],
        "edges": [
            (0, 1, 4),   # (source, destination, weight)
            (0, 2, 1),
            (2, 1, 2),
            (1, 3, 1),
            (2, 3, 5)
        ]
    }

Advantages over Dijkstra:
    - Handles negative weights
    - Detects negative cycles

Disadvantages:
    - Slower than Dijkstra: O(V*E) vs O(E log V)

Example:
    >>> graph = {
    ...     "nodes": [0, 1, 2, 3],
    ...     "edges": [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
    ... }
    >>> result = bellmanford(graph, 0, 3)
    >>> print(result)
    ([0, 2, 1, 3], 4)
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

def bellmanford(graph, start, end):
    """
    Finds shortest path using Bellman-Ford algorithm, handles negative weights.

    Args:
        graph (dict): Graph with "nodes" list and "edges" list of (u, v, weight) tuples
        start: Starting node
        end: Destination node

    Returns:
        tuple: (path, distance) or string "Negative cycle detected" or None if no path

    Time Complexity: O(V * E)
        - V-1 iterations of edge relaxation
        - Each iteration checks all E edges
        - Additional O(E) for cycle detection
        - Dominant term: O(V * E)

    Space Complexity: O(V)
        - dist and parent dictionaries
    """
    dist = {node: float("inf") for node in graph["nodes"]}                   # O(V) loop in all nodes
    dist[start], V, E, parent = 0, len(graph["nodes"]), graph["edges"], {start: None}

    for _ in range(V - 1):                                                   # O(V = 1) loop in all nodes
        for edge in E:                                                       # O(E) loop in all edges
                                                                             # O(V * E)
            u, v, weight = edge[0], edge[1], edge[2]
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                parent[v] = u

    for edge in E:                                                           # O(E) loop in all edges again
        u, v, weight = edge[0], edge[1], edge[2]
        if dist[u] + weight < dist[v]:
            return "Negative cycle detected"

    if dist[end] == float("inf"):
        return None

    return rebuild_path(parent, end), dist[end]                              # O(V) Big-O from rebuild patch
                                                                             # O(V * E) + O(E) + O(V) -> dominant term
                                                                             # time complexity -> O(V * E)
                                                                             # Space Complexity -> O(V) dist, visited...


