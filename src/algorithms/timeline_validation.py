from src.algorithms.cycle_detection import detect_cycle
from src.algorithms.topological_sort import topological_sort


def validate_timeline(timeline, graph):
    errors = []

    for event in timeline.get_all_events():
        for dependency in event.dependencies:
            if not timeline.event_exists(dependency):
                errors.append(
                    f"Event {event.id} depends on missing event {dependency}"
                )

    for operation in timeline.get_time_travel_operations():
        if not timeline.event_exists(operation.target_event_id):
            errors.append(
                f"Operation {operation.operation_id} targets a missing event"
            )

    if detect_cycle(graph):
        errors.append("Causal dependency graph contains a cycle")

    order = topological_sort(graph)

    if order is None:
        errors.append("Timeline cannot be topologically ordered")

    return {
        "is_valid": len(errors) == 0,
        "errors": errors,
        "valid_order": order
    }