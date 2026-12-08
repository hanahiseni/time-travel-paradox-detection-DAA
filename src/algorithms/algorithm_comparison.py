
import time

from src.algorithms.cycle_detection import detect_cycle
from src.algorithms.topological_sort import topological_sort
from src.algorithms.scc import find_scc


def compare_algorithms(graph, repetitions=10):

    if (
        not isinstance(repetitions, int)
        or isinstance(repetitions, bool)
        or repetitions <= 0
    ):
        raise ValueError("Repetitions must be a positive integer.")

    algorithms = {
        "DFS Cycle Detection": {
            "function": detect_cycle,
            "time_complexity": "O(V + E)",
            "space_complexity": "O(V)"
        },
        "Topological Sort": {
            "function": topological_sort,
            "time_complexity": "O(V + E)",
            "space_complexity": "O(V)"
        },
        "Tarjan SCC": {
            "function": find_scc,
            "time_complexity": "O(V + E)",
            "space_complexity": "O(V)"
        }
    }

    results = {}

    for name, details in algorithms.items():
        execution_times = []
        result = None

        for _ in range(repetitions):
            start_time = time.perf_counter()
            result = details["function"](graph)
            end_time = time.perf_counter()

            execution_times.append(end_time - start_time)

        results[name] = {
            "execution_time": sum(execution_times) / repetitions,
            "repetitions": repetitions,
            "time_complexity": details["time_complexity"],
            "space_complexity": details["space_complexity"],
            "result": result
        }

    return results
