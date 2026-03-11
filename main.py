"""
Main script to run shortest path algorithm benchmarks
"""

from algorithms.bfs import BFS
from algorithms.dijkstra import dijkstra
from algorithms.bellmanford import bellmanford
from algorithms.floydwarshall import floydwarshall
from algorithms.Astar import AStar, heuristic

from analysis.runner import ShortestPathRunner
from analysis.plotter import ResultsPlotter


def main():
    runner = ShortestPathRunner()

    # Define test sizes
    sizes_small = [10, 20, 30, 50, 75, 100]  # For slower algorithms
    sizes_medium = [50, 100, 200, 300, 500]  # For medium algorithms
    sizes_large = [100, 200, 500, 1000, 1500]  # For fast algorithms
    sizes_floyd = [10, 20, 30, 40, 50]  # Floyd-Warshall (O(V³) is VERY slow)

    print("=" * 70)
    print("SHORTEST PATH ALGORITHMS - EXPERIMENTAL ANALYSIS")
    print("=" * 70)

    # ========================================================================
    # BFS - O(V + E)
    # ========================================================================
    print("\n" + "=" * 70)
    print("Testing BFS (Unweighted) - O(V + E)")
    print("=" * 70)
    runner.run_experiment(
        BFS,
        "BFS",
        runner.generate_random_graph_unweighted,
        sizes_large,
        iterations=5,
        edge_probability=0.3
    )

    # ========================================================================
    # Dijkstra - O(E log V)
    # ========================================================================
    print("\n" + "=" * 70)
    print("Testing Dijkstra (Weighted, Non-negative) - O(E log V)")
    print("=" * 70)
    runner.run_experiment(
        dijkstra,
        "Dijkstra",
        runner.generate_random_graph_weighted,
        sizes_large,
        iterations=5,
        edge_probability=0.3
    )

    # ========================================================================
    # A* - O(E log V) worst case
    # ========================================================================
    print("\n" + "=" * 70)
    print("Testing A* (Grid-based with heuristic) - O(E log V)")
    print("=" * 70)
    runner.run_astar_experiment(
        AStar,
        "A*",
        heuristic,
        [10, 20, 30, 40, 50, 60, 70],  # Grid sizes (10x10, 20x20, etc.)
        iterations=5
    )

    # ========================================================================
    # Bellman-Ford - O(V·E)
    # ========================================================================
    print("\n" + "=" * 70)
    print("Testing Bellman-Ford (Negative weights allowed) - O(V·E)")
    print("=" * 70)
    runner.run_experiment(
        bellmanford,
        "Bellman-Ford",
        runner.generate_bellman_ford_graph,
        sizes_medium,
        iterations=3,
        edge_probability=0.3
    )

    # ========================================================================
    # Floyd-Warshall - O(V³)
    # ========================================================================
    print("\n" + "=" * 70)
    print("Testing Floyd-Warshall (All-pairs shortest path) - O(V³)")
    print("=" * 70)
    runner.run_floyd_warshall_experiment(
        floydwarshall,
        "Floyd-Warshall",
        sizes_floyd,
        iterations=3
    )

    # ========================================================================
    # Save and plot
    # ========================================================================
    print("\n" + "=" * 70)
    print("SAVING RESULTS AND GENERATING PLOTS")
    print("=" * 70)

    runner.save_results()

    df = runner.get_dataframe()
    plotter = ResultsPlotter(df)
    plotter.generate_all_plots()

    print("\n" + "=" * 70)
    print("✅ ANALYSIS COMPLETE!")
    print("=" * 70)
    print("📂 Check the results/ folder for:")
    print("   - experimental_results.csv (raw data)")
    print("   - graphs/ (all visualizations)")
    print("=" * 70)


if __name__ == "__main__":
    main()