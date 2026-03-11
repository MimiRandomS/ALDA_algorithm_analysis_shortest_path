from collections import deque

"""
Breadth-First Search (BFS) Algorithm for Shortest Path

Description:
    BFS finds the shortest path in unweighted graphs by exploring nodes level by level.
    It uses a queue (FIFO) to visit nodes in breadth-first order.

Time Complexity: O(V + E)
    - V: number of vertices (nodes)
    - E: number of edges
    - We visit each node once (V) and explore each edge once (E)

Space Complexity: O(V)
    - Queue can grow up to V nodes
    - Visited set stores up to V nodes
    - Parent dictionary stores up to V entries

Use Cases:
    - Unweighted graphs
    - Finding shortest path in terms of number of edges
    - Social network analysis (degrees of separation)
    - Web crawlers

Graph Format:
    graph = {
        0: [1, 2],
        1: [0, 3, 4],
        2: [0, 4],
        3: [1],
        4: [1, 2]
    }

Example:
    >>> graph = {0: [1, 2], 1: [0, 3], 2: [0, 3], 3: [1, 2]}
    >>> path = BFS(graph, 0, 3)
    >>> print(path)
    [0, 1, 3]
"""


def rebuild_path(parent, end):
    """
    Reconstructs the path from start to end using parent pointers.

    Args:
        parent (dict): Dictionary mapping each node to its parent
        end: The destination node

    Returns:
        list: Path from start to end

    Time Complexity: O(V) worst case - path could include all nodes
    Space Complexity: O(V) - stores the path
    """
    path, current = [], end
    while current is not None:                                          # O(V) worst case, loop in all nodes
                                                                        # O(1) best case, two nodes connected
        path.append(current)
        current = parent[current]
    return path[::-1]                                                   # O(V) loop in all nodes

def BFS(graph, start, end):
    """
    Finds shortest path in an unweighted graph using Breadth-First Search.

    Args:
        graph (dict): Adjacency list representation {node: [neighbors]}
        start: Starting node
        end: Destination node

    Returns:
        list or None: Shortest path from start to end, or None if no path exists

    Time Complexity: O(V + E)
        - O(V): visiting each vertex once
        - O(E): exploring each edge once
        - Dominant term: O(V + E)

    Space Complexity: O(V)
        - queue, visited, parent can each grow to V nodes
    """
    queue, visited, parent = deque([start]), {start}, {start: None}
    while queue:                                                        # O(V) depend of how many nodes are there
        current = queue.popleft()
        if current == end:
            return rebuild_path(parent, end)                            # O(V) big-o of rebuild
        for neighbor in graph[current]:                                 # O(E) loop in all neighbors or vertices
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)
    return None

                                                                        # O(V) + O(E) -> dominant term
                                                                        # time complexity -> O(V + E)
                                                                        # memory complexity -> O(V) queue, visited, parent could grow to equal numbers of nodes