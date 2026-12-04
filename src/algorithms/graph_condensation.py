from src.algorithms.scc import find_scc
from src.algorithms.graph import Graph


def build_condensation_graph(graph):
    components = find_scc(graph)

    condensation_graph = Graph()
    component_map = {}

    for index, component in enumerate(components):
        component_id = f"C{index}"

        condensation_graph.add_node(component_id)

        for node in component:
            component_map[node] = component_id

    for node in graph.get_nodes():
        source_component = component_map[node]

        for neighbor in graph.get_neighbors(node):
            destination_component = component_map[neighbor]

            if source_component != destination_component:
                condensation_graph.add_edge(
                    source_component,
                    destination_component
                )

    return condensation_graph, component_map, components