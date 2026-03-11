import heapq

"""
Dijkstra's Algorithm for Shortest Path

Description:
    Dijkstra finds the shortest path in weighted graphs with non-negative edge weights.
    It uses a priority queue (min-heap) to always explore the node with smallest distance first.

Time Complexity: O(E log V)
    - With binary heap implementation
    - E: number of edges
    - V: number of vertices
    - Each edge relaxation costs O(log V) due to heap operations

Space Complexity: O(V)
    - Distance dictionary: O(V)
    - Priority queue: O(V)
    - Parent dictionary: O(V)
    - Visited set: O(V)

Use Cases:
    - GPS navigation and routing
    - Network routing protocols (OSPF)
    - Flight route optimization
    - Any shortest path problem with non-negative weights

Graph Format:
    graph = {
        0: [(1, 4), (2, 1)],  # node: [(neighbor, weight), ...]
        1: [(0, 4), (3, 1)],
        2: [(0, 1), (3, 5)],
        3: [(1, 1), (2, 5)]
    }

Important:
    - Does NOT work with negative edge weights
    - For negative weights, use Bellman-Ford instead

Example:
    >>> graph = {0: [(1, 4), (2, 1)], 1: [(3, 1)], 2: [(1, 2), (3, 5)], 3: []}
    >>> path, distance = dijkstra(graph, 0, 3)
    >>> print(f"Path: {path}, Distance: {distance}")
    Path: [0, 2, 1, 3], Distance: 4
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

def dijkstra(graph, start, end):
    """
    Finds shortest path in a weighted graph using Dijkstra's algorithm.

    Args:
        graph (dict): Adjacency list {node: [(neighbor, weight), ...]}
        start: Starting node
        end: Destination node

    Returns:
        tuple: (path, distance) where path is list of nodes and distance is total weight,
               or (None, inf) if no path exists

    Time Complexity: O(E log V)
        - O(V log V): each vertex extracted from heap once
        - O(E log V): each edge relaxed with heap push
        - Dominant term: O(E log V) in dense graphs

    Space Complexity: O(V)
        - dist, parent, visited, priority_queue all store O(V) elements
    """
    dist = {node: float("inf") for node in graph}                            # O(V) loop in all nodes
    dist[start], parent, visited = 0, {start: None}, set()
    priority_queue = [(0, start)]
    while priority_queue:                                                    # O(Log v) because heapq is a binary heap
                                                                             # the operations cost log V
        current_dist, current = heapq.heappop(priority_queue)                # O(Log v) operation from a binary heap

        if current in visited:
            continue

        visited.add(current)
        if current == end:
            return rebuild_path(parent, end), dist[current]                  # O(V) Big-o rebuild path
        for neighbor, weight in graph[current]:                              # O(E) worst case, loop in all edges
            new_dist = dist[current] + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                parent[neighbor] = current
                heapq.heappush(priority_queue, (new_dist, neighbor))    # O(Log v) operation from a binary heap
    return None, float("inf")
                                                                             # O(V X Log V) + O(E X Log V) -> dominant term
                                                                             # time complexity -> O(E log V)
                                                                             # best case -> O(log V)
                                                                             # Space Complexity -> O(V) dist, visited...
