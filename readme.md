
# 🗺️ Shortest Path Algorithms - Experimental Analysis

Comprehensive implementation and performance analysis of 5 fundamental shortest path algorithms: BFS, Dijkstra, Bellman-Ford, Floyd-Warshall, and A*.

Part of the **Algorithm Analysis and Design (ALDA)** course at Escuela Colombiana de Ingeniería Julio Garavito.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Algorithms Implemented](#-algorithms-implemented)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Testing](#-testing)
- [Results & Visualizations](#-results--visualizations)
- [Big-O Analysis](#-big-o-analysis)
- [Dependencies](#-dependencies)
- [Contact](#-contact)
- [License](#-license)

---

## 🎯 Overview

This project implements and analyzes **5 shortest path algorithms** across different graph types:

- **Unweighted graphs** (BFS)
- **Weighted graphs with non-negative edges** (Dijkstra, A*)
- **Graphs with negative edges** (Bellman-Ford)
- **All-pairs shortest paths** (Floyd-Warshall)

Each algorithm includes:
- ✅ Full Python implementation with detailed Big-O comments
- ✅ Comprehensive unit tests (pytest)
- ✅ Experimental performance benchmarks
- ✅ Comparative visualizations

---

## 🔬 Algorithms Implemented

| Algorithm | Time Complexity | Space Complexity | Use Case |
|-----------|----------------|------------------|----------|
| **BFS** | O(V + E) | O(V) | Unweighted graphs, shortest hop count |
| **Dijkstra** | O(E log V) | O(V) | Weighted graphs (non-negative weights) |
| **Bellman-Ford** | O(V·E) | O(V) | Graphs with negative weights, cycle detection |
| **Floyd-Warshall** | O(V³) | O(V²) | All-pairs shortest paths |
| **A*** | O(E log V)* | O(V) | Informed search with heuristics (e.g., grids) |

*A* complexity depends on heuristic quality

---

## 📁 Project Structure

```
ALDA_algorithm_analysis_shortest_path/
│
├── algorithms/              # Algorithm implementations
│   ├── __init__.py
│   ├── bfs.py              # Breadth-First Search
│   ├── dijkstra.py         # Dijkstra's Algorithm
│   ├── bellmanford.py      # Bellman-Ford Algorithm
│   ├── floydwarshall.py    # Floyd-Warshall Algorithm
│   └── Astar.py            # A* Search Algorithm
│
├── analysis/               # Benchmarking & visualization
│   ├── __init__.py
│   ├── runner.py           # Graph generators & benchmarking
│   └── plotter.py          # Results visualization
│
├── tests/                  # Unit tests
│   ├── __init__.py
│   └── test_algorithms.py  # Pytest test suite
│
├── results/                # Generated results (created on run)
│   ├── experimental_results.csv
│   └── graphs/             # Performance plots
│
├── main.py                 # Main benchmark script
├── requirements.txt        # Python dependencies
├── .gitignore
└── README.md
```

---

## 🚀 Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/MimiRandomS/ALDA_algorithm_analysis_shortest_path.git
cd ALDA_algorithm_analysis_shortest_path
```

2. **Create virtual environment (recommended)**
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

---

## 💻 Usage

### Run Complete Analysis

Execute the full benchmark suite (generates CSV + graphs):

```bash
python main.py
```

**Output:**
- `results/experimental_results.csv` - Raw performance data
- `results/graphs/*.png` - Comparative visualizations

### Run Individual Algorithms

```python
from algorithms.bfs import BFS
from algorithms.dijkstra import dijkstra

# Example: BFS on unweighted graph
graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}
path = BFS(graph, start=0, end=3)
print(path)  # [0, 1, 3]

# Example: Dijkstra on weighted graph
graph_weighted = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}
path, distance = dijkstra(graph_weighted, start=0, end=3)
print(f"Path: {path}, Distance: {distance}")
# Path: [0, 2, 1, 3], Distance: 4
```

---

## 🧪 Testing

### Run All Tests

```bash
pytest tests/ -v
```

### Run with Coverage

```bash
pip install pytest-cov
pytest tests/ --cov=algorithms --cov-report=html
```

### Test Structure

- **20 test cases** covering:
  - Simple paths
  - Edge cases (single node, no path)
  - Negative weights (Bellman-Ford)
  - Negative cycle detection
  - All-pairs computation (Floyd-Warshall)
  - Heuristic admissibility (A*)

---

## 📊 Results & Visualizations

The analysis generates the following plots:

### 1. **Overall Comparison**
![All Algorithms](results/graphs/comparison_all.png)
*Performance comparison across all 5 algorithms*

### 2. **Complexity Classes**
![By Complexity](results/graphs/comparison_by_complexity.png)
*Algorithms grouped by Big-O complexity*

### 3. **Fast vs Slow**
![Fast vs Slow](results/graphs/fast_vs_slow.png)
*Comparison of O(E log V) vs O(V·E) and O(V³)*

### 4. **Dijkstra vs A***
![Dijkstra vs A*](results/graphs/dijkstra_vs_astar.png)
*Impact of heuristic guidance*

### 5. **Individual Scalability**
Individual plots for each algorithm showing growth rate.

---

## 🧮 Big-O Analysis

### **BFS - Breadth-First Search**

```python
Time Complexity: O(V + E)
    - Visit each vertex once: O(V)
    - Explore each edge once: O(E)
    - Total: O(V + E)

Space Complexity: O(V)
    - Queue: O(V)
    - Visited set: O(V)
    - Parent dict: O(V)
```

**Best for:** Unweighted graphs, finding shortest hop count

---

### **Dijkstra's Algorithm**

```python
Time Complexity: O(E log V)
    - Binary heap operations: O(log V)
    - Each vertex extracted once: O(V log V)
    - Each edge relaxed: O(E log V)
    - Dominant: O(E log V)

Space Complexity: O(V)
    - Priority queue: O(V)
    - Distance array: O(V)
```

**Best for:** Weighted graphs with non-negative edges (GPS, routing)

---

### **Bellman-Ford Algorithm**

```python
Time Complexity: O(V·E)
    - Relax all edges V-1 times: O(V·E)
    - Cycle detection: O(E)
    - Total: O(V·E)

Space Complexity: O(V)
    - Distance array: O(V)
    - Parent array: O(V)
```

**Best for:** Graphs with negative weights, detecting negative cycles

---

### **Floyd-Warshall Algorithm**

```python
Time Complexity: O(V³)
    - Three nested loops over V vertices
    - No dependencies on edges

Space Complexity: O(V²)
    - Distance matrix: V×V
    - Next matrix: V×V
```

**Best for:** All-pairs shortest paths in dense graphs

---

### **A* Search**

```python
Time Complexity: O(E log V) worst case
    - Worst case (h=0): degrades to Dijkstra → O(E log V)
    - Best case (perfect heuristic): O(V)
    - Depends on heuristic quality

Space Complexity: O(V)
    - Open set: O(V)
    - Closed set: O(V)
    - g_score, f_score: O(V) each
```

**Best for:** Pathfinding in games, grids with known heuristics

---

## 📦 Dependencies

```
pandas>=1.5.0
matplotlib>=3.6.0
pytest>=7.3.0
pytest-cov>=4.0.0  # Optional, for coverage reports
```

Install all:
```bash
pip install -r requirements.txt
```

---

## 🎓 Educational Context

This project demonstrates:

1. **Algorithm Implementation**
   - Clean, documented code
   - Proper Big-O analysis in comments
   - Multiple graph representations

2. **Software Engineering Practices**
   - Test-driven development (TDD)
   - Modular architecture
   - Version control (Git)

3. **Experimental Analysis**
   - Empirical complexity validation
   - Statistical rigor (median of multiple runs)
   - Professional visualizations

4. **Theoretical Understanding**
   - Trade-offs between algorithms
   - When to use each approach
   - Impact of graph properties on performance

---

## 📚 References

- **Introduction to Algorithms** (CLRS) - Cormen, Leiserson, Rivest, Stein
- **Algorithm Design** - Kleinberg & Tardos
- [Shortest Path Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/shortest-path-algorithms/)
- [A* Pathfinding - Red Blob Games](https://www.redblobgames.com/pathfinding/a-star/introduction.html)

---

## 📧 Contact

**Geronimo Martinez Nuñez**  
Systems Engineering Student  
Escuela Colombiana de Ingeniería Julio Garavito

- GitHub: [@MimiRandomS](https://github.com/MimiRandomS)
- LinkedIn: [geronimo-martinez-nunez](https://www.linkedin.com/in/geronimo-martinez-nunez/)

---

## 📄 License

This project is for educational purposes as part of the ALDA course curriculum.

---

## 🙏 Acknowledgments

- Professor **Nicolas Quevedo** - Algorithm Analysis and Design (ALDA)
- Escuela Colombiana de Ingeniería Julio Garavito
- Course materials and workshops

---

**⭐ If you found this helpful, please star the repository!**
