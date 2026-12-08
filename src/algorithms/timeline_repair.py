

from numbers import Real

from src.algorithms.graph import Graph
from src.algorithms.timeline_validation import validate_timeline
from src.algorithms.paradox_detection import detect_paradoxes
from src.optimization.branch_bound import branch_and_bound



def build_graph(timeline):
    graph = Graph()

    events = timeline.get_all_events()

    for event in events:
        graph.add_node(event.id)

    for event in events:
        for dependency in event.dependencies:
            if timeline.event_exists(dependency):
                graph.add_edge(dependency, event.id)

        if event.is_time_travel and event.target_event_id:
            if timeline.event_exists(event.target_event_id):
                graph.add_edge(event.id, event.target_event_id)

    return graph



def remove_dependent_events(timeline, event_id):
    if not timeline.event_exists(event_id):
        return False

    events_to_remove = {event_id}

    changed = True

    while changed:
        changed = False

        for event in timeline.get_all_events():
            if event.id in events_to_remove:
                continue

            if any(
                dependency in events_to_remove
                for dependency in event.dependencies
            ):
                events_to_remove.add(event.id)
                changed = True

    for current_id in events_to_remove:
        timeline.remove_event(current_id)

    return True


def mark_operation_applied(timeline, operation):
    timeline.time_travel_operations = [
        item
        for item in timeline.time_travel_operations
        if item.operation_id != operation.operation_id
    ]


def apply_repair(timeline, operation):
    if (
        not isinstance(operation.cost, Real)
        or isinstance(operation.cost, bool)
        or operation.cost < 0
    ):
        return False

    if operation.operation_type == "remove":
        result = remove_dependent_events(
            timeline,
            operation.target_event_id
        )

    elif operation.operation_type == "modify":
        event = timeline.get_event(operation.target_event_id)

        if (
            event is None
            or not isinstance(operation.modifications, dict)
            or not operation.modifications
        ):
            return False

        if any(
            not hasattr(event, attribute)
            for attribute in operation.modifications
        ):
            return False

        result = timeline.update_event(
            operation.target_event_id,
            **operation.modifications
        )

    elif operation.operation_type == "delay":
        if (
            not isinstance(operation.new_timestamp, Real)
            or isinstance(operation.new_timestamp, bool)
        ):
            return False

        result = timeline.update_event(
            operation.target_event_id,
            timestamp=operation.new_timestamp
        )

    elif operation.operation_type == "prevent":
        event = timeline.get_event(operation.target_event_id)

        if event is None or not event.is_time_travel:
            return False

        result = remove_dependent_events(
            timeline,
            operation.target_event_id
        )

    else:
        return False

    if result:
        mark_operation_applied(timeline, operation)

    return result


def is_consistent(timeline):
    graph = build_graph(timeline)

    validation = validate_timeline(timeline, graph)
    paradoxes = detect_paradoxes(timeline, graph)

    return validation["is_valid"] and len(paradoxes) == 0


def find_minimum_repair(timeline, repair_operations, max_states=1000):
    return branch_and_bound(
        timeline=timeline,
        repair_operations=repair_operations,
        apply_repair=apply_repair,
        is_consistent=is_consistent,
        max_states=max_states
    )
