# Time Travel Paradox Detection and Timeline Optimization

## Project Description

This project is a graph-based system for analyzing historical timelines and time-travel operations. It models events and their causal dependencies, checks timeline consistency, detects causal paradoxes, and searches for lower-cost repairs when inconsistencies are found.

The system is implemented in Python. Timeline data is provided through JSON input files, while graph algorithms and optimization techniques are used to analyze the events and possible timeline modifications.

## Features

- **Timeline Modeling:** Stores historical events, timestamps, locations, affected entities, dependencies, consequences, and time-travel information.
- **Directed Graph Representation:** Represents events as vertices and causal/dependency relationships as directed edges.
- **Cycle Detection:** Uses Depth-First Search (DFS) to detect cycles in the event graph.
- **Topological Sorting:** Uses Kahn's algorithm to produce a valid ordering when the graph is acyclic.
- **Strongly Connected Components:** Uses Tarjan's algorithm to identify strongly connected components.
- **Graph Condensation:** Builds a condensed graph in which strongly connected components are represented as single vertices.
- **Paradox Detection:** Detects causal contradictions, including Grandfather Paradox cases represented by the input event data.
- **Paradox Analysis:** Reports events involved in a detected paradox and analyzes the causal path associated with it.
- **Timeline Validation:** Checks event references, dependencies, timestamps, chronological constraints, and time-travel target relationships.
- **Alternative Timeline Search:** Searches combinations of events for alternative timelines and applies pruning and an exploration limit.
- **Timeline Repair:** Evaluates available repair operations and their costs to find a consistent repair with minimum cost among the operations supplied to the optimizer.
- **Algorithm Comparison:** Compares selected graph algorithms using measured execution time and theoretical complexity information.
- **Performance Measurement:** Records execution time and Python-traced memory usage, along with search and analysis metrics.
- **Scalability Testing:** Includes test cases for timelines of different sizes, including a 50-event test case.

## Algorithms and Complexity

Let:

- **V** be the number of vertices (events) in the graph.
- **E** be the number of directed edges (dependencies/causal relationships).

| Algorithm | Purpose | Time Complexity | Space Complexity |
|---|---|---:|---:|
| DFS Cycle Detection | Detects cycles in a directed graph | O(V + E) | O(V) |
| Topological Sort (Kahn's Algorithm) | Produces a topological ordering of an acyclic graph | O(V + E) | O(V) |
| Tarjan SCC | Finds strongly connected components | O(V + E) | O(V) |
| Graph Condensation | Constructs a graph of strongly connected components | O(V + E) | O(V + E) |
| Alternative Timeline Search | Explores combinations of events and checks candidate timelines | O(2^V × (V + E)) worst case | O(V + E) per stored graph/candidate, excluding accumulated results |
| Branch and Bound | Searches for a minimum-cost repair among supplied operations | Exponential in the worst case | Exponential in the worst case, depending on the search tree |

The alternative-timeline and Branch and Bound searches can have exponential worst-case complexity. Pruning and configured exploration limits reduce the amount of search performed in practice, but do not change the worst-case complexity guarantee.

## Project Structure

```text
time-travel-paradox-detection-DAA/
|
|-- data/
|   |-- input/
|       |-- small_timeline.json
|       |-- medium_timeline.json
|       |-- large_timeline.json
|       |-- sample_timeline.json
|
|-- src/
|   |-- algorithms/
|   |   |-- algorithm_comparison.py
|   |   |-- alternative_timelines.py
|   |   |-- cycle_detection.py
|   |   |-- graph.py
|   |   |-- graph_condensation.py
|   |   |-- paradox_analysis.py
|   |   |-- paradox_detection.py
|   |   |-- scc.py
|   |   |-- timeline_repair.py
|   |   |-- timeline_validation.py
|   |   |-- topological_sort.py
|   |   |-- __init__.py
|   |
|   |-- models/
|   |   |-- event.py
|   |   |-- time_travel_operation.py
|   |   |-- timeline_model.py
|   |   |-- __init__.py
|   |
|   |-- optimization/
|   |   |-- branch_bound.py
|   |   |-- __init__.py
|   |
|   |-- paradox/
|   |   |-- __init__.py
|   |
|   |-- services/
|   |   |-- analysis_service.py
|   |   |-- timeline_service.py
|   |   |-- __init__.py
|   |
|   |-- utils/
|       |-- performance_metrics.py
|       |-- __init__.py
|
|-- tests/
|   |-- test_algorithm_comparison.py
|   |-- test_alternatives.py
|   |-- test_branch_bound.py
|   |-- test_graph.py
|   |-- test_graph_condensation.py
|   |-- test_paradox.py
|   |-- test_performance.py
|   |-- test_repair.py
|   |-- test_scalability.py
|   |-- test_timeline_validation.py
|   |-- __init__.py
|
|-- main.py
|-- README.md
|-- .gitignore
```

## Input Data

The project includes four JSON files in `data/input/`:

- **small_timeline.json:** A small timeline containing 4 events.
- **medium_timeline.json:** A medium timeline containing 8 events.
- **large_timeline.json:** A larger timeline containing 20 events.
- **sample_timeline.json:** An additional example containing event and time-travel information.

The input data can describe event identifiers, names, timestamps, locations, affected entities, dependencies, consequences, time-travel targets, contradiction references, modification costs, time-travel operations, and the maximum number of alternative timelines to explore, where applicable.

## Installation and Execution

### Requirements

- Python 3
- Git (required only for cloning the repository)

### Clone the repository

```bash
git clone https://github.com/hanahiseni/time-travel-paradox-detection-DAA.git
```

### Navigate to the project directory

```bash
cd time-travel-paradox-detection-DAA
```

### Run the application

```bash
py main.py
```

The application analyzes the Small, Medium, and Large timelines and prints the analysis, validation, paradox detection, repair, alternative-search, algorithm-comparison, and performance results in the console.

If the `py` launcher is not available on your system, run the application with:

```bash
python main.py
```

## Testing

The project uses Python's built-in `unittest` framework.

Run all tests from the project root directory:

```bash
py -m unittest discover -s tests -v
```

Alternatively:

```bash
python -m unittest discover -s tests -v
```

The test suite covers:

- Graph creation and graph operations.
- Cycle detection and topological sorting.
- Strongly connected components and graph condensation.
- Paradox detection and paradox analysis.
- Timeline validation, including time-travel target relationships.
- Alternative timeline generation and search limits.
- Branch and Bound optimization.
- Timeline repair operations and repair costs.
- Algorithm comparison.
- Execution-time and memory measurements.
- Scalability testing, including a 50-event timeline.

The latest test run recorded during project development completed **93 automated tests successfully**.

## Performance Evaluation

During execution, the system records performance and search metrics, including:

- Execution time.
- Python-traced memory usage.
- Number of analyzed events.
- Number of alternative timelines or candidate combinations examined.
- Number of explored and pruned search states.
- Minimum repair cost found.
- Search-space reduction and pruning measurements.
- Whether the configured search limit was reached.
- Whether optimality was proven for the repair search.

Memory measurements use Python's `tracemalloc` and therefore represent traced Python memory allocations rather than the total memory used by the operating-system process.

## Technologies

- Python 3
- Directed Graphs and Graph Algorithms
- JSON
- Branch and Bound Optimization
- Python `unittest`
- Git and GitHub 