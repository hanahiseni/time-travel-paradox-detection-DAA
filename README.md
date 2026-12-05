# Time Travel Paradox Detection and Timeline Optimization

## Project Description

This project is a graph-based system developed to detect time-travel paradoxes, analyze causal dependencies between historical events, validate timelines, and find minimum-cost repairs.

The system models events and their dependencies using a directed graph. It applies graph algorithms and optimization techniques to identify inconsistencies and generate alternative valid timelines.

## Features

- **Timeline Modeling:** Represents historical events, timestamps, dependencies, and time-travel operations.
- **Graph Representation:** Models causal relationships using a directed graph.
- **Cycle Detection:** Detects cycles in event dependencies using DFS.
- **Topological Sorting:** Determines a valid ordering of events using Kahn's algorithm.
- **Strongly Connected Components:** Identifies strongly connected components using Tarjan's algorithm.
- **Paradox Detection:** Detects causal contradictions, including the Grandfather Paradox.
- **Timeline Validation:** Checks event dependencies, timestamps, and time-travel operations.
- **Alternative Timelines:** Generates alternative valid timelines using search and pruning techniques.
- **Timeline Optimization:** Uses the Branch and Bound algorithm to find minimum-cost timeline repairs.
- **Algorithm Comparison:** Compares graph algorithms based on execution time and theoretical complexity.
- **Performance Analysis:** Measures execution time and memory usage.

## Algorithms

| Algorithm | Purpose | Time Complexity |
|---|---|---|
| DFS Cycle Detection | Detects cycles in the graph | O(V + E) |
| Topological Sort | Finds a valid event ordering | O(V + E) |
| Tarjan SCC | Finds strongly connected components | O(V + E) |
| Alternative Timeline Search | Explores valid event combinations | Exponential in the worst case |
| Branch and Bound | Finds minimum-cost repairs | Exponential in the worst case |

Where:
- V represents the number of vertices (events).
- E represents the number of edges (dependencies).

## Project Structure

```text
time-travel-paradox-detection-DAA/
│
├── data/
│   └── input/
│       ├── small_timeline.json
│       ├── medium_timeline.json
│       ├── large_timeline.json
│       └── sample_timeline.json
│
├── src/
│   ├── algorithms/
│   │   ├── algorithm_comparison.py
│   │   ├── alternative_timelines.py
│   │   ├── cycle_detection.py
│   │   ├── graph.py
│   │   ├── graph_condensation.py
│   │   ├── paradox_analysis.py
│   │   ├── paradox_detection.py
│   │   ├── scc.py
│   │   ├── timeline_repair.py
│   │   ├── timeline_validation.py
│   │   ├── topological_sort.py
│   │   └── __init__.py
│   │
│   ├── models/
│   │   ├── event.py
│   │   ├── timeline_model.py
│   │   ├── time_travel_operation.py
│   │   └── __init__.py
│   │
│   ├── optimization/
│   │   ├── branch_bound.py
│   │   └── __init__.py
│   │
│   ├── paradox/
│   │   └── __init__.py
│   │
│   ├── services/
│   │   ├── analysis_service.py
│   │   ├── timeline_service.py
│   │   └── __init__.py
│   │
│   └── utils/
│       ├── performance_metrics.py
│       └── __init__.py
│
├── tests/
│   ├── test_alternatives.py
│   ├── test_graph.py
│   ├── test_paradox.py
│   ├── test_performance.py
│   ├── test_repair.py
│   └── __init__.py
│
├── main.py
├── README.md
└── .gitignore
```

## Input Data

The project includes three main test scenarios:

- **Small Timeline:** Tests the system with 4 events.
- **Medium Timeline:** Tests the system with 8 events.
- **Large Timeline:** Tests the system with 20 events.

An additional sample timeline is provided as an example.

Input timelines are stored in JSON format and contain event information, causal dependencies, and time-travel operations.

## Installation and Execution

### Requirements

- Python 3
- Git

### Run the project

Clone the repository:

```bash
git clone https://github.com/hanahiseni/time-travel-paradox-detection-DAA.git
```

Navigate to the project directory:

```bash
cd time-travel-paradox-detection-DAA
```

Run the application:

```bash
py main.py
```

The application analyzes the small, medium, and large timelines and displays the results in the console.

## Testing

Run all automated tests using:

```bash
py -m unittest discover -s tests -v
```

The test suite covers graph operations, paradox detection, timeline repair, alternative timeline generation, and performance metrics.

## Performance Evaluation

The system evaluates timelines of different sizes and records:

- Execution time
- Memory usage
- Number of analyzed events
- Number of explored alternative timelines
- Number of pruned search states
- Minimum repair cost
- Search-space reduction

These measurements help evaluate the algorithms' behavior as the number of events increases.

## Technologies

- Python
- Graph Algorithms
- JSON
- Git and GitHub
- Unit Testing