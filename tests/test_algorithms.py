"""
Unit Tests for Shortest Path Algorithms (Parametrized Version)
"""

import pytest
from algorithms.bfs import BFS
from algorithms.dijkstra import dijkstra
from algorithms.bellmanford import bellmanford
from algorithms.floydwarshall import floydwarshall, rebuild_path_FW
from algorithms.Astar import AStar, heuristic

# ============================================================================
# TEST GRAPHS
# ============================================================================

graph_unweighted = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 4],
    3: [1, 5],
    4: [1, 2, 5],
    5: [3, 4]
}

graph_weighted = {
    0: [(1, 4), (2, 1)],
    1: [(0, 4), (3, 1)],
    2: [(0, 1), (1, 2), (3, 5)],
    3: [(1, 1), (2, 5)]
}

graph_bellman = {
    "nodes": [0, 1, 2, 3],
    "edges": [
        (0, 1, 4), (0, 2, 1),
        (1, 0, 4), (1, 3, 1),
        (2, 0, 1), (2, 1, 2), (2, 3, 5),
        (3, 1, 1), (3, 2, 5)
    ]
}

graph_grid = {
    (0, 0): [((1, 0), 1), ((0, 1), 1)],
    (1, 0): [((0, 0), 1), ((2, 0), 1), ((1, 1), 1)],
    (0, 1): [((0, 0), 1), ((1, 1), 1), ((0, 2), 1)],
    (2, 0): [((1, 0), 1), ((2, 1), 1)],
    (1, 1): [((1, 0), 1), ((0, 1), 1), ((2, 1), 1), ((1, 2), 1)],
    (0, 2): [((0, 1), 1), ((1, 2), 1)],
    (2, 1): [((2, 0), 1), ((1, 1), 1), ((2, 2), 1)],
    (1, 2): [((1, 1), 1), ((0, 2), 1), ((2, 2), 1)],
    (2, 2): [((2, 1), 1), ((1, 2), 1)]
}

# ============================================================================
# BFS TEST CASES
# ============================================================================

bfs_test_cases = [
    # (graph, start, end, expected_path_exists, expected_start, expected_end)
    (graph_unweighted, 0, 5, True, 0, 5),      # Normal path
    (graph_unweighted, 0, 1, True, 0, 1),      # Direct connection
    (graph_unweighted, 0, 0, True, 0, 0),      # Same node
    ({0: [1], 1: [0], 2: [3], 3: [2]}, 0, 3, False, None, None),  # No path
]

@pytest.mark.parametrize("graph,start,end,path_exists,exp_start,exp_end", bfs_test_cases)
def test_bfs(graph, start, end, path_exists, exp_start, exp_end):
    """Test BFS on various graph scenarios"""
    path = BFS(graph, start, end)

    if path_exists:
        assert path is not None
        assert path[0] == exp_start
        assert path[-1] == exp_end
    else:
        assert path is None

# ============================================================================
# DIJKSTRA TEST CASES
# ============================================================================

dijkstra_test_cases = [
    # (graph, start, end, expected_distance, path_should_exist)
    (graph_weighted, 0, 3, 4, True),      # Optimal: 0->2->1->3 = 1+2+1 = 4
    (graph_weighted, 0, 1, 3, True),      # Optimal: 0->2->1 = 1+2 = 3
    (graph_weighted, 0, 0, 0, True),      # Same node
    ({0: [(1, 5)], 1: [(0, 5)], 2: [(3, 2)], 3: [(2, 2)]}, 0, 3, float("inf"), False),  # No path
]

@pytest.mark.parametrize("graph,start,end,expected_dist,path_exists", dijkstra_test_cases)
def test_dijkstra(graph, start, end, expected_dist, path_exists):
    """Test Dijkstra on various weighted graphs"""
    path, distance = dijkstra(graph, start, end)

    assert distance == expected_dist

    if path_exists:
        assert path is not None
        assert path[0] == start
        assert path[-1] == end
    else:
        assert path is None

# ============================================================================
# BELLMAN-FORD TEST CASES
# ============================================================================

bellman_test_cases = [
    # (graph, start, end, expected_distance, expected_result_type)
    # result_type: "path", "no_path", "negative_cycle"
    (graph_bellman, 0, 3, 4, "path"),
    (graph_bellman, 0, 0, 0, "path"),
    (
        {
            "nodes": [0, 1, 2],
            "edges": [(0, 1, 1), (1, 2, -3), (2, 0, 1)]  # Negative cycle
        },
        0, 2, None, "negative_cycle"
    ),
    (
        {
            "nodes": [0, 1, 2, 3],
            "edges": [(0, 1, 1), (2, 3, 1)]  # Disconnected
        },
        0, 3, None, "no_path"
    ),
]

@pytest.mark.parametrize("graph,start,end,expected_dist,result_type", bellman_test_cases)
def test_bellmanford(graph, start, end, expected_dist, result_type):
    """Test Bellman-Ford with negative weights and cycle detection"""
    result = bellmanford(graph, start, end)

    if result_type == "negative_cycle":
        assert result == "Negative cycle detected"
    elif result_type == "no_path":
        assert result is None
    elif result_type == "path":
        path, distance = result
        assert distance == expected_dist
        assert path[0] == start
        assert path[-1] == end

# ============================================================================
# A* TEST CASES
# ============================================================================

astar_test_cases = [
    # (graph, start, end, path_exists, min_path_length)
    (graph_grid, (0, 0), (2, 2), True, 5),    # Diagonal across grid
    (graph_grid, (0, 0), (1, 0), True, 2),    # Adjacent
    (graph_grid, (0, 0), (0, 0), True, 1),    # Same node
    (
        {(0, 0): [((0, 1), 1)], (0, 1): [((0, 0), 1)], (2, 2): [((2, 3), 1)], (2, 3): [((2, 2), 1)]},
        (0, 0), (2, 2), False, None
    ),  # No path
]

@pytest.mark.parametrize("graph,start,end,path_exists,min_length", astar_test_cases)
def test_astar(graph, start, end, path_exists, min_length):
    """Test A* on grid graphs"""
    path = AStar(graph, start, end, heuristic)

    if path_exists:
        assert path is not None
        assert path[0] == start
        assert path[-1] == end
        assert len(path) >= min_length
    else:
        assert path is None

# ============================================================================
# FLOYD-WARSHALL TESTS (no parametrize - specific matrix checks)
# ============================================================================

def test_floydwarshall_all_pairs():
    """Test Floyd-Warshall computes all shortest paths"""
    graph_floyd = {
        "nodes": 4,
        "edges": [(0, 1, 3), (0, 2, 8), (1, 2, 1), (1, 3, 5), (2, 3, 2)]
    }
    dist, next_matrix = floydwarshall(graph_floyd)

    assert dist[0][3] == 6  # 0->1->2->3 = 3+1+2
    assert dist[0][0] == 0
    assert dist[1][3] == 3  # 1->2->3 = 1+2

def test_floydwarshall_path_reconstruction():
    """Test Floyd-Warshall path reconstruction"""
    graph_floyd = {
        "nodes": 4,
        "edges": [(0, 1, 3), (1, 2, 1), (2, 3, 2)]
    }
    dist, next_matrix = floydwarshall(graph_floyd)
    path = rebuild_path_FW(next_matrix, 0, 3)

    assert path == [0, 1, 2, 3]

def test_floydwarshall_no_path():
    """Test Floyd-Warshall when no path exists"""
    disconnected = {
        "nodes": 4,
        "edges": [(0, 1, 1), (2, 3, 1)]
    }
    dist, next_matrix = floydwarshall(disconnected)

    assert dist[0][3] == float("inf")
    assert rebuild_path_FW(next_matrix, 0, 3) is None

# ============================================================================
# EDGE CASES
# ============================================================================

def test_single_node_all_algorithms():
    """Test all algorithms handle single-node graphs"""
    # BFS
    assert BFS({0: []}, 0, 0) == [0]

    # Dijkstra
    path, dist = dijkstra({0: []}, 0, 0)
    assert path == [0] and dist == 0

    # A*
    assert AStar({(0, 0): []}, (0, 0), (0, 0), heuristic) == [(0, 0)]