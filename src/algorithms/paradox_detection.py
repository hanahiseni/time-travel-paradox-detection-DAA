from src.algorithms.cycle_detection import detect_cycle
from src.algorithms.graph_condensation import build_condensation_graph


def detect_paradoxes(timeline, graph):
    paradoxes = []

    components = []

    if detect_cycle(graph):
        condensation_graph, component_map, components = (
            build_condensation_graph(graph)
        )

        for component in components:
            if len(component) > 1:
                paradoxes.append({
                    "type": "Causal cycle",
                    "events": component,
                    "description": "A causal dependency cycle was detected."
                })

            elif graph.has_edge(component[0], component[0]):
                paradoxes.append({
                    "type": "Self dependency",
                    "events": component,
                    "description": "An event depends on itself."
                })

    for operation in timeline.get_time_travel_operations():
        if operation.operation_type == "prevent":
            target_event = timeline.get_event(
                operation.target_event_id
            )

            if target_event is None:
                continue

            for event in timeline.get_all_events():
                if event.id == target_event.id:
                    continue

                if event.id in target_event.dependencies:
                    if event.timestamp > target_event.timestamp:
                        paradoxes.append({
                            "type": "Temporal contradiction",
                            "events": [event.id, target_event.id],
                            "description": (
                                "A time-travel operation may prevent "
                                "an event required by another event."
                            )
                        })

    return paradoxes