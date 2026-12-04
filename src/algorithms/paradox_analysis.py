
from src.algorithms.scc import find_strongly_connected_components


def analyze_paradoxes(graph):
    components = find_strongly_connected_components(graph)

    paradoxes = []

    for component in components:
        if len(component) > 1:
            component_edges = []

            for node in component:
                for neighbor in graph.get_neighbors(node):
                    if neighbor in component:
                        component_edges.append((node, neighbor))

            paradoxes.append({
                "events": component,
                "dependencies": component_edges
            })

        elif component:
            node = component[0]

            if node in graph.get_neighbors(node):
                paradoxes.append({
                    "events": component,
                    "dependencies": [(node, node)]
                })

    return paradoxes
