
from collections import deque


def topological_sort(graph):
    in_degree = {}

    for node in graph.get_nodes():
        in_degree[node] = 0

    for node in graph.get_nodes():
        for neighbor in graph.get_neighbors(node):
            in_degree[neighbor] += 1

    queue = deque()

    for node in in_degree:
        if in_degree[node] == 0:
            queue.append(node)

    result = []

    while queue:
        current = queue.popleft()
        result.append(current)

        for neighbor in graph.get_neighbors(current):
            in_degree[neighbor] -= 1

            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    if len(result) != graph.get_node_count():
        return None

    return result
