
def find_scc(graph):
    index = 0
    stack = []
    indices = {}
    low_link = {}
    on_stack = set()
    components = []

    def dfs(node):
        nonlocal index

        indices[node] = index
        low_link[node] = index
        index += 1

        stack.append(node)
        on_stack.add(node)

        for neighbor in graph.get_neighbors(node):
            if neighbor not in indices:
                dfs(neighbor)
                low_link[node] = min(
                    low_link[node],
                    low_link[neighbor]
                )

            elif neighbor in on_stack:
                low_link[node] = min(
                    low_link[node],
                    indices[neighbor]
                )

        if low_link[node] == indices[node]:
            component = []

            while True:
                current = stack.pop()
                on_stack.remove(current)
                component.append(current)

                if current == node:
                    break

            components.append(component)

    for node in graph.get_nodes():
        if node not in indices:
            dfs(node)

    return components
