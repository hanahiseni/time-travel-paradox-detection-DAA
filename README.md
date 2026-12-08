# Time Travel Paradox Detection and Timeline Optimization

## Project Description

This project is a graph-based system developed to detect time-travel paradoxes, analyze causal dependencies between historical events, validate timelines, and find minimum-cost repairs.

The system models historical events and their dependencies using a directed graph. It applies graph algorithms and optimization techniques to identify inconsistencies, analyze causal relationships, and generate alternative valid timelines.

## Features

- **Timeline Modeling:** Represents historical events, timestamps, dependencies, and time-travel operations.
- **Graph Representation:** Models causal relationships between events using a directed graph.
- **Cycle Detection:** Detects cycles in event dependencies using Depth-First Search (DFS).
- **Topological Sorting:** Determines a valid ordering of events using Kahn's algorithm.
- **Strongly Connected Components:** Identifies strongly connected components using Tarjan's algorithm.
- **Graph Condensation:** Represents strongly connected components as a condensed directed acyclic graph.
- **Paradox Detection:** Detects causal contradictions, including the Grandfather Paradox.
- **Paradox Analysis:** Identifies events and dependencies responsible for causal contradictions.
- **Timeline Validation:** Checks event dependencies, timestamps, chronological order, and time-travel operations.
- **Alternative Timelines:** Generates alternative valid timelines using search and pruning techniques.
- **Timeline Optimization:** Uses the Branch and Bound algorithm to find minimum-cost timeline repairs.
- **Algorithm Comparison:** Compares graph algorithms based on execution time and theoretical complexity.
- **Performance Analysis:** Measures execution time and memory usage during timeline analysis.
- **Scalability Testing:** Evaluates the system using timelines with different numbers of events.

## Algorithms

| Algorithm | Purpose | Time Complexity |
|---|---|---|
| DFS Cycle Detection | Detects cycles in the directed graph | O(V + E) |
| Topological Sort (Kahn's Algorithm) | Finds a valid ordering of events | O(V + E) |
| Tarjan SCC | Identifies strongly connected components | O(V + E) |
| Graph Condensation | Constructs a condensed graph from strongly connected components | O(V + E) |
| Alternative Timeline Search | Explores valid event combinations | O(2^V × (V + E)) in the worst case |
| Branch and Bound | Finds minimum-cost timeline repairs | Exponential in the worst case |

Where:

- **V** represents the number of vertices (events).
- **E** represents the number of edges (dependencies).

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
|   |   |-- timeline_model.py
|   |   |-- time_travel_operation.py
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
|   |-- test_alternatives.py
|   |-- test_branch_bound.py
|   |-- test_graph.py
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

The project includes four JSON timeline files:

- **Small Timeline:** Contains 4 events and is used to test the system with a small dataset.
- **Medium Timeline:** Contains 8 events and is used to evaluate the system with a medium-sized dataset.
- **Large Timeline:** Contains 20 events and is used to evaluate the system with a larger dataset.
- **Sample Timeline:** Provides an additional example of timeline input data.

Input timelines are stored in JSON format and contain event information, timestamps, causal dependencies, consequences, and time-travel operations.

## Installation and Execution

### Requirements

- Python 3
- Git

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

The application analyzes the Small, Medium, and Large timelines and displays the results in the console.

## Testing

The project uses Python's built-in `unittest` framework for automated testing.

Run all tests using:

```bash
py -m unittest discover -s tests -v
```

The test suite covers:

- Graph operations and graph representation.
- Cycle detection and paradox analysis.
- Strongly connected components and graph condensation.
- Topological sorting.
- Timeline validation.
- Alternative timeline generation.
- Branch and Bound algorithm.
- Timeline repair operations and minimum-cost repair.
- Performance metrics.
- Scalability testing with a 50-event timeline.

The project currently includes **68 automated tests**, all of which pass successfully.

## Performance Evaluation

The system evaluates timelines of different sizes and records:

- Execution time.
- Memory usage.
- Number of analyzed events.
- Number of explored alternative timelines.
- Number of examined combinations.
- Number of pruned search states.
- Minimum repair cost.
- Search-space reduction.
- Whether the search limit was reached.
- Whether optimality was proven.

These measurements help evaluate algorithm behavior and compare performance as the number of events increases.

## Technologies

- Python
- Graph Algorithms
- JSON
- Git and GitHub
- Unit Testing (`unittest`)
