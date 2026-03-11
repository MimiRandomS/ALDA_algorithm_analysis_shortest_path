
"""
Floyd-Warshall Algorithm for All-Pairs Shortest Paths

Description:
    Floyd-Warshall finds shortest paths between ALL pairs of vertices.
    Uses dynamic programming with a 3-nested loop structure.

Time Complexity: O(V³)
    - Three nested loops, each iterating V times
    - V: number of vertices

Space Complexity: O(V²)
    - Distance matrix: V × V
    - Next matrix (for path reconstruction): V × V

Use Cases:
    - Finding shortest paths between ALL pairs of nodes
    - Dense graphs where many queries are needed
    - Transitive closure computation
    - Graph diameter calculation

Graph Format:
    graph = {
        "nodes": 4,  # number of nodes (0 to 3)
        "edges": [
            (0, 1, 4),   # (source, destination, weight)
            (0, 2, 1),
            (2, 1, 2),
            (1, 3, 1),
            (2, 3, 5)
        ]
    }

Advantages:
    - Simple implementation
    - Works with negative weights (but not negative cycles)
    - Computes ALL pairs at once

Disadvantages:
    - O(V³) can be slow for large graphs
    - Uses O(V²) memory

Comparison:
    - For single source: Use Dijkstra or Bellman-Ford
    - For all pairs in sparse graph: Run Dijkstra V times → O(V * E log V)
    - For all pairs in dense graph: Use Floyd-Warshall → O(V³)

Example:
    >>> graph = {"nodes": 4, "edges": [(0, 1, 3), (1, 2, 1), (2, 3, 2)]}
    >>> dist, next_matrix = floydwarshall(graph)
    >>> path = rebuild_path_FW(next_matrix, 0, 3)
    >>> print(f"Path: {path}, Distance: {dist[0][3]}")
    Path: [0, 1, 2, 3], Distance: 6
"""

def rebuild_path_FW(matrix_next, u, v):
    """
    Reconstructs path from u to v using Floyd-Warshall's next matrix.

    Args:
        matrix_next (list): V×V matrix storing next node in optimal path
        u (int): Source node
        v (int): Destination node

    Returns:
        list or None: Path from u to v, or None if no path exists

    Time Complexity: O(V) worst case
    Space Complexity: O(V) for storing path
    """
    if matrix_next[u][v] is None:
        return None
    path = [u]
    while u != v:                                                   # O(V) max path is v - 1
        u = matrix_next[u][v]
        path.append(u)
    return path

def floydwarshall(graph):
    """
    Computes shortest paths between all pairs of vertices.

    Args:
        graph (dict): Graph with "nodes" (int) and "edges" list of (u, v, weight)

    Returns:
        tuple: (dist, next_matrix)
            - dist: V×V matrix of shortest distances
            - next_matrix: V×V matrix for path reconstruction

    Time Complexity: O(V³)
        - O(V²): initialization of dist and next matrices
        - O(E): processing edges
        - O(V³): three nested loops for DP
        - Dominant term: O(V³)

    Space Complexity: O(V²)
        - dist matrix: V×V
        - next matrix: V×V
    """
    V = graph["nodes"]
    dist = [[float("inf") for _ in range(V)] for _ in range(V)]     # O(V^2) Loop in loop in V
    matrix_next = [[None for _ in range(V)] for _ in range(V)]      # O(V^2) Loop in loop in V
    E = graph["edges"]

    for i in range(V):                                              # O(V) Loop in nodes
        dist[i][i] = 0

    for edge in E:                                                  # O(E) Loop in edges
        u, v, weight = edge[0], edge[1], edge[2]
        dist[u][v] = weight
        matrix_next[u][v] = v

    for k in range(V):                                              # O(V) Loop in nodes
        for i in range(V):                                          # O(V) Loop in nodes
            for j in range(V):                                      # O(V) Loop in nodes
                                                                    # O(V^3) Loop in loop's
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    matrix_next[i][j] = matrix_next[i][k]

    return dist, matrix_next
                                                                    # O(V^3) + O(V^2) + O(E) -> dominant term
                                                                    # time complexity -> O(V^3)
                                                                    # Space Complexity -> O(V^2) dist, matrix_next...
