"""
Results Plotter for Shortest Path Algorithms

Generates comparative visualizations of algorithm performance.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os


class ResultsPlotter:
    def __init__(self, df: pd.DataFrame):
        self.df = df

        # Ensure results/graphs directory exists
        os.makedirs('results/graphs', exist_ok=True)

    def plot_all_algorithms(self, save_path: str = 'results/graphs/comparison_all.png'):
        """Plot all algorithms on the same graph"""
        plt.figure(figsize=(14, 8))

        for algorithm in self.df['Algorithm'].unique():
            data = self.df[self.df['Algorithm'] == algorithm]
            plt.plot(data['Size'], data['Time'],
                     marker='o', linewidth=2.5, markersize=8,
                     label=algorithm)

        plt.xlabel('Number of Nodes (V)', fontsize=13, fontweight='bold')
        plt.ylabel('Execution Time (seconds)', fontsize=13, fontweight='bold')
        plt.title('Shortest Path Algorithms - Performance Comparison',
                  fontsize=16, fontweight='bold', pad=20)
        plt.legend(fontsize=11, loc='upper left')
        plt.grid(True, alpha=0.3, linestyle='--')
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✅ Saved: {save_path}")
        plt.close()

    def plot_by_complexity_class(self, save_path: str = 'results/graphs/comparison_by_complexity.png'):
        """Separate algorithms by complexity class"""
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))

        # Define complexity groups
        groups = {
            'O(V + E) - BFS': ['BFS'],
            'O(E log V) - Dijkstra & A*': ['Dijkstra', 'A*'],
            'O(V·E) - Bellman-Ford': ['Bellman-Ford'],
            'O(V³) - Floyd-Warshall': ['Floyd-Warshall']
        }

        for idx, (title, algorithms) in enumerate(groups.items()):
            ax = axes[idx // 2, idx % 2]

            for algorithm in algorithms:
                if algorithm in self.df['Algorithm'].values:
                    data = self.df[self.df['Algorithm'] == algorithm]
                    ax.plot(data['Size'], data['Time'],
                            marker='o', linewidth=2.5, markersize=8,
                            label=algorithm)

            ax.set_xlabel('Graph Size (nodes)', fontsize=12, fontweight='bold')
            ax.set_ylabel('Time (seconds)', fontsize=12, fontweight='bold')
            ax.set_title(title, fontsize=13, fontweight='bold')
            ax.legend(fontsize=10)
            ax.grid(True, alpha=0.3, linestyle='--')

        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✅ Saved: {save_path}")
        plt.close()

    def plot_fast_vs_slow(self, save_path: str = 'results/graphs/fast_vs_slow.png'):
        """Compare fast (BFS, Dijkstra, A*) vs slow (Bellman-Ford, Floyd-Warshall)"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

        # Fast algorithms
        fast = ['BFS', 'Dijkstra', 'A*']
        for algorithm in fast:
            if algorithm in self.df['Algorithm'].values:
                data = self.df[self.df['Algorithm'] == algorithm]
                ax1.plot(data['Size'], data['Time'],
                         marker='o', linewidth=2.5, markersize=8,
                         label=algorithm)

        ax1.set_xlabel('Graph Size (nodes)', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Execution Time (seconds)', fontsize=12, fontweight='bold')
        ax1.set_title('Fast Algorithms: O(V+E) and O(E log V)',
                      fontsize=13, fontweight='bold')
        ax1.legend(fontsize=11)
        ax1.grid(True, alpha=0.3, linestyle='--')

        # Slow algorithms
        slow = ['Bellman-Ford', 'Floyd-Warshall']
        for algorithm in slow:
            if algorithm in self.df['Algorithm'].values:
                data = self.df[self.df['Algorithm'] == algorithm]
                ax2.plot(data['Size'], data['Time'],
                         marker='s', linewidth=2.5, markersize=8,
                         label=algorithm)

        ax2.set_xlabel('Graph Size (nodes)', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Execution Time (seconds)', fontsize=12, fontweight='bold')
        ax2.set_title('Slower Algorithms: O(V·E) and O(V³)',
                      fontsize=13, fontweight='bold')
        ax2.legend(fontsize=11)
        ax2.grid(True, alpha=0.3, linestyle='--')

        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✅ Saved: {save_path}")
        plt.close()

    def plot_dijkstra_vs_astar(self, save_path: str = 'results/graphs/dijkstra_vs_astar.png'):
        """Compare Dijkstra vs A* (both O(E log V))"""
        plt.figure(figsize=(12, 7))

        for algorithm in ['Dijkstra', 'A*']:
            if algorithm in self.df['Algorithm'].values:
                data = self.df[self.df['Algorithm'] == algorithm]
                plt.plot(data['Size'], data['Time'],
                         marker='o', linewidth=3, markersize=10,
                         label=algorithm)

        plt.xlabel('Graph Size (nodes)', fontsize=13, fontweight='bold')
        plt.ylabel('Execution Time (seconds)', fontsize=13, fontweight='bold')
        plt.title('Dijkstra vs A*: Impact of Heuristic Guidance',
                  fontsize=15, fontweight='bold', pad=20)
        plt.legend(fontsize=12, loc='upper left')
        plt.grid(True, alpha=0.4, linestyle='--')
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✅ Saved: {save_path}")
        plt.close()

    def plot_scalability(self, save_path: str = 'results/graphs/scalability.png'):
        """Show how each algorithm scales with input size"""
        algorithms = self.df['Algorithm'].unique()
        n_algorithms = len(algorithms)

        fig, axes = plt.subplots(1, n_algorithms, figsize=(5 * n_algorithms, 5))

        if n_algorithms == 1:
            axes = [axes]

        for idx, algorithm in enumerate(algorithms):
            data = self.df[self.df['Algorithm'] == algorithm]

            axes[idx].plot(data['Size'], data['Time'],
                           marker='o', linewidth=2.5, markersize=8,
                           color='#2E86AB')

            axes[idx].set_xlabel('Graph Size', fontsize=11, fontweight='bold')
            axes[idx].set_ylabel('Time (s)', fontsize=11, fontweight='bold')
            axes[idx].set_title(f'{algorithm}', fontsize=12, fontweight='bold')
            axes[idx].grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"✅ Saved: {save_path}")
        plt.close()

    def plot_individual(self, save_dir: str = 'results/graphs/individual/'):
        """Create individual plot for each algorithm"""
        os.makedirs(save_dir, exist_ok=True)

        for algorithm in self.df['Algorithm'].unique():
            data = self.df[self.df['Algorithm'] == algorithm]

            plt.figure(figsize=(10, 6))
            plt.plot(data['Size'], data['Time'],
                     marker='o', linewidth=2.5, markersize=10,
                     color='#118AB2')

            plt.xlabel('Graph Size (nodes)', fontsize=13, fontweight='bold')
            plt.ylabel('Execution Time (seconds)', fontsize=13, fontweight='bold')
            plt.title(f'{algorithm} - Experimental Performance Analysis',
                      fontsize=14, fontweight='bold', pad=15)
            plt.grid(True, alpha=0.4, linestyle='--')
            plt.tight_layout()

            filename = f"{save_dir}{algorithm.lower().replace(' ', '_').replace('*', 'star')}.png"
            plt.savefig(filename, dpi=300, bbox_inches='tight')
            print(f"✅ Saved: {filename}")
            plt.close()

    def generate_all_plots(self):
        """Generate all available plots"""
        print("\n" + "=" * 60)
        print("Generating all plots...")
        print("=" * 60)

        self.plot_all_algorithms()
        self.plot_by_complexity_class()
        self.plot_fast_vs_slow()

        if 'Dijkstra' in self.df['Algorithm'].values and 'A*' in self.df['Algorithm'].values:
            self.plot_dijkstra_vs_astar()

        self.plot_scalability()
        self.plot_individual()

        print("\n✅ All plots generated successfully!")