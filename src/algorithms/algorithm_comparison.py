import time

from src.algorithms.cycle_detection import detect_cycle
from src.algorithms.topological_sort import topological_sort
from src.algorithms.scc import find_scc


def compare_algorithms(graph):
    algorithms = {
        "DFS Cycle Detection": detect_cycle,
        "Topological Sort": topological_sort,
        "Tarjan SCC": find_scc
    }

    results = {}

    for name, algorithm in algorithms.items():
        start_time = time.perf_counter()

        result = algorithm(graph)

        end_time = time.perf_counter()

        results[name] = {
            "execution_time": end_time - start_time,
            "result": result
        }

    return results