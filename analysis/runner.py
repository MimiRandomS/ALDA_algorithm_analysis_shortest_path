"""
Algorithm Benchmark Runner for Shortest Path Algorithms

Generates different graph types and measures execution time across varying sizes.
"""

import time
import random
from typing import Callable, List, Dict
import statistics
import pandas as pd


class ShortestPathRunner:
    def __init__(self):
        self.results = []

    # ========================================================================
    # GRAPH GENERATORS
    # ========================================================================

    def generate_random_graph_unweighted(self, num_nodes: int, edge_probability: float = 0.3) -> Dict:
        """
        Generate random unweighted graph (adjacency list)

        Args:
            num_nodes: Number of nodes in graph
            edge_probability: Probability of edge between any two nodes

        Returns:
            Graph as adjacency list {node: [neighbors]}
        """
        graph = {i: [] for i in range(num_nodes)}

        for i in range(num_nodes):
            for j in range(i + 1, num_nodes):
                if random.random() < edge_probability:
                    graph[i].append(j)
                    graph[j].append(i)  # Undirected

        return graph

    def generate_random_graph_weighted(self, num_nodes: int, edge_probability: float = 0.3) -> Dict:
        """
        Generate random weighted graph (adjacency list with weights)

        Returns:
            Graph as {node: [(neighbor, weight), ...]}
        """
        graph = {i: [] for i in range(num_nodes)}

        for i in range(num_nodes):
            for j in range(i + 1, num_nodes):
                if random.random() < edge_probability:
                    weight = random.randint(1, 100)
                    graph[i].append((j, weight))
                    graph[j].append((i, weight))  # Undirected

        return graph

    def generate_bellman_ford_graph(self, num_nodes: int, edge_probability: float = 0.3) -> Dict:
        """
        Generate graph in Bellman-Ford format with potential negative weights

        Returns:
            {"nodes": [...], "edges": [(u, v, weight), ...]}
        """
        nodes = list(range(num_nodes))
        edges = []

        for i in range(num_nodes):
            for j in range(i + 1, num_nodes):
                if random.random() < edge_probability:
                    # 80% positive, 20% negative weights
                    weight = random.randint(1, 100) if random.random() > 0.2 else random.randint(-50, -1)
                    edges.append((i, j, weight))
                    edges.append((j, i, weight))  # Undirected

        return {"nodes": nodes, "edges": edges}

    def generate_floyd_warshall_graph(self, num_nodes: int, edge_probability: float = 0.3) -> Dict:
        """
        Generate graph in Floyd-Warshall format

        Returns:
            {"nodes": num_nodes, "edges": [(u, v, weight), ...]}
        """
        edges = []

        for i in range(num_nodes):
            for j in range(i + 1, num_nodes):
                if random.random() < edge_probability:
                    weight = random.randint(1, 100)
                    edges.append((i, j, weight))
                    edges.append((j, i, weight))  # Undirected

        return {"nodes": num_nodes, "edges": edges}

    def generate_grid_graph(self, grid_size: int) -> Dict:
        """
        Generate 2D grid graph for A* (Manhattan distance)

        Args:
            grid_size: Size of grid (grid_size x grid_size)

        Returns:
            Graph as {(x,y): [((nx,ny), weight), ...]}
        """
        graph = {}

        for x in range(grid_size):
            for y in range(grid_size):
                neighbors = []

                # 4-directional movement (up, down, left, right)
                for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < grid_size and 0 <= ny < grid_size:
                        neighbors.append(((nx, ny), 1))  # Weight = 1 for grid

                graph[(x, y)] = neighbors

        return graph

    # ========================================================================
    # BENCHMARKING
    # ========================================================================

    def measure_time(self, algorithm: Callable, *args) -> float:
        """Measure execution time of algorithm using time.perf_counter()"""
        start = time.perf_counter()
        algorithm(*args)
        end = time.perf_counter()
        return end - start

    def run_experiment(self,
                       algorithm: Callable,
                       algorithm_name: str,
                       graph_generator: Callable,
                       sizes: List[int],
                       iterations: int = 5,
                       **generator_kwargs) -> None:
        """
        Run algorithm on different graph sizes and record times

        Args:
            algorithm: The pathfinding function to test
            algorithm_name: Name for display
            graph_generator: Function to generate graphs
            sizes: List of graph sizes to test
            iterations: Number of times to run each size
            **generator_kwargs: Additional args for graph generator
        """
        print(f"\nRunning experiments for {algorithm_name}...")

        for size in sizes:
            times = []

            for _ in range(iterations):
                # Generate graph
                graph = graph_generator(size, **generator_kwargs)

                # Choose start and end nodes
                start, end = 0, size - 1

                # Special handling for grid graphs
                if algorithm_name in ["A*"]:
                    start, end = (0, 0), (size - 1, size - 1)

                # Measure time
                try:
                    execution_time = self.measure_time(algorithm, graph, start, end)
                    times.append(execution_time)
                except Exception as e:
                    print(f"    Error at size {size}: {e}")
                    continue

            if times:
                median_time = statistics.median(times)
                self.results.append({
                    'Algorithm': algorithm_name,
                    'Size': size,
                    'Time': median_time
                })
                print(f"  Size {size:5d}: {median_time:.6f}s (median of {iterations} runs)")

    def run_floyd_warshall_experiment(self,
                                      algorithm: Callable,
                                      algorithm_name: str,
                                      sizes: List[int],
                                      iterations: int = 3) -> None:
        """
        Special runner for Floyd-Warshall (no start/end needed)
        """
        print(f"\nRunning experiments for {algorithm_name}...")

        for size in sizes:
            times = []

            for _ in range(iterations):
                graph = self.generate_floyd_warshall_graph(size)

                try:
                    execution_time = self.measure_time(algorithm, graph)
                    times.append(execution_time)
                except Exception as e:
                    print(f"    Error at size {size}: {e}")
                    continue

            if times:
                median_time = statistics.median(times)
                self.results.append({
                    'Algorithm': algorithm_name,
                    'Size': size,
                    'Time': median_time
                })
                print(f"  Size {size:5d}: {median_time:.6f}s (median of {iterations} runs)")

    def run_astar_experiment(self,
                            algorithm: Callable,
                            algorithm_name: str,
                            heuristic: Callable,
                            sizes: List[int],
                            iterations: int = 5) -> None:
        """
        Special runner for A* with heuristic
        """
        print(f"\nRunning experiments for {algorithm_name}...")

        for size in sizes:
            times = []

            for _ in range(iterations):
                graph = self.generate_grid_graph(size)
                start, end = (0, 0), (size - 1, size - 1)

                try:
                    execution_time = self.measure_time(algorithm, graph, start, end, heuristic)
                    times.append(execution_time)
                except Exception as e:
                    print(f"    Error at size {size}: {e}")
                    continue

            if times:
                median_time = statistics.median(times)
                self.results.append({
                    'Algorithm': algorithm_name,
                    'Size': size,
                    'Time': median_time
                })
                print(f"  Size {size:5d}x{size:5d} grid: {median_time:.6f}s (median of {iterations} runs)")

    # ========================================================================
    # RESULTS
    # ========================================================================

    def get_dataframe(self) -> pd.DataFrame:
        """Return results as pandas DataFrame"""
        return pd.DataFrame(self.results)

    def save_results(self, filename: str = 'results/experimental_results.csv'):
        """Save results to CSV"""
        df = self.get_dataframe()
        df.to_csv(filename, index=False)
        print(f"\n✅ Results saved to {filename}")