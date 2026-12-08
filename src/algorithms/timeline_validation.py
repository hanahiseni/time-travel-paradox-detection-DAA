
from numbers import Real

from src.algorithms.cycle_detection import detect_cycle
from src.algorithms.topological_sort import topological_sort


def is_valid_timestamp(value):
    return isinstance(value, Real) and not isinstance(value, bool)


def is_valid_cost(value):
    return (
        isinstance(value, Real)
        and not isinstance(value, bool)
        and value >= 0
    )


def validate_timeline(timeline, graph):
    errors = []
    events = timeline.get_all_events()

    event_map = {
        event.id: event
        for event in events
    }

    expected_edges = set()

    for event in events:
        if not is_valid_timestamp(event.timestamp):
            errors.append(
                f"Event {event.id} has an invalid timestamp"
            )

        if not is_valid_cost(event.modification_cost):
            errors.append(
                f"Event {event.id} has an invalid modification cost"
            )

        if event.is_time_travel:
            if not is_valid_timestamp(event.destination_time):
                errors.append(
                    f"Time travel event {event.id} has an invalid destination time"
                )
        elif event.destination_time is not None:
            errors.append(
                f"Event {event.id} has a destination time but is not a time travel event"
            )

        for dependency in event.dependencies:
            if dependency not in event_map:
                errors.append(
                    f"Event {event.id} depends on missing event {dependency}"
                )
                continue

            expected_edges.add((dependency, event.id))

            dependency_event = event_map[dependency]

            if (
                not is_valid_timestamp(event.timestamp)
                or not is_valid_timestamp(dependency_event.timestamp)
            ):
                continue

            dependency_time = dependency_event.timestamp

            if (
                dependency_event.is_time_travel
                and is_valid_timestamp(dependency_event.destination_time)
            ):
                dependency_time = dependency_event.destination_time

            if event.timestamp < dependency_time:
                errors.append(
                    f"Event {event.id} occurs before its dependency {dependency}"
                )

        if event.is_time_travel and event.target_event_id:
            if event.target_event_id not in event_map:
                errors.append(
                    f"Time travel event {event.id} targets missing event "
                    f"{event.target_event_id}"
                )
            else:
                expected_edges.add(
                    (event.id, event.target_event_id)
                )

    graph_nodes = set(graph.get_nodes())
    expected_nodes = set(event_map)

    if graph_nodes != expected_nodes:
        errors.append(
            "Graph nodes do not match timeline events"
        )

    actual_edges = set()

    for node in graph.get_nodes():
        for neighbor in graph.get_neighbors(node):
            actual_edges.add((node, neighbor))

    if actual_edges != expected_edges:
        errors.append(
            "Graph edges do not match timeline dependencies and time travel targets"
        )

    for operation in timeline.get_time_travel_operations():
        target = event_map.get(operation.target_event_id)

        if target is None:
            errors.append(
                f"Operation {operation.operation_id} targets a missing event"
            )
            continue

        if not is_valid_cost(operation.cost):
            errors.append(
                f"Operation {operation.operation_id} has an invalid cost"
            )

        if operation.operation_type not in (
            "remove",
            "modify",
            "delay",
            "prevent"
        ):
            errors.append(
                f"Operation {operation.operation_id} has an invalid operation type"
            )
            continue

        if operation.operation_type == "delay":
            if not is_valid_timestamp(operation.new_timestamp):
                errors.append(
                    f"Delay operation {operation.operation_id} has an invalid new timestamp"
                )

        elif operation.operation_type == "modify":
            if (
                not isinstance(operation.modifications, dict)
                or not operation.modifications
            ):
                errors.append(
                    f"Modify operation {operation.operation_id} has invalid modifications"
                )
            elif any(
                key not in (
                    "name",
                    "timestamp",
                    "location",
                    "affected_entities",
                    "dependencies",
                    "consequences",
                    "modification_cost",
                    "is_time_travel",
                    "destination_time",
                    "target_event_id",
                    "contradicts_event_id"
                )
                for key in operation.modifications
            ):
                errors.append(
                    f"Modify operation {operation.operation_id} contains unsupported fields"
                )

        elif operation.operation_type == "prevent":
            if not target.is_time_travel:
                errors.append(
                    f"Prevent operation {operation.operation_id} targets an event that is not time travel"
                )

    has_cycle = detect_cycle(graph)

    if has_cycle:
        errors.append(
            "Causal dependency graph contains a cycle"
        )

    order = topological_sort(graph)

    if order is None and not has_cycle:
        errors.append(
            "Timeline cannot be topologically ordered"
        )

    return {
        "is_valid": len(errors) == 0,
        "errors": errors,
        "valid_order": order
    }
