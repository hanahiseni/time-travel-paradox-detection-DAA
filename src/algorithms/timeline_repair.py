
import heapq
from itertools import count
from copy import deepcopy

from src.algorithms.graph import Graph
from src.algorithms.timeline_validation import validate_timeline
from src.algorithms.paradox_detection import detect_paradoxes


def build_graph(timeline):
    graph = Graph()

    for event in timeline.get_all_events():
        graph.add_node(event.id)

    for event in timeline.get_all_events():
        for dependency in event.dependencies:
            if timeline.event_exists(dependency):
                graph.add_edge(dependency, event.id)

    return graph


def remove_dependent_events(timeline, event_id):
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
    if operation.operation_type == "remove":
        if not timeline.event_exists(operation.target_event_id):
            return False

        result = remove_dependent_events(
            timeline,
            operation.target_event_id
        )

    elif operation.operation_type == "modify":
        result = timeline.update_event(
            operation.target_event_id,
            **operation.modifications
        )

    elif operation.operation_type == "delay":
        if operation.new_timestamp is None:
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
    queue = []
    counter = count()
    visited = set()

    heapq.heappush(
        queue,
        (0, next(counter), 0, deepcopy(timeline), [])
    )

    explored = 0

    while queue and explored < max_states:
        cost, _, start_index, current_timeline, applied = (
            heapq.heappop(queue)
        )

        state = tuple(
            (
                event.id,
                event.timestamp,
                event.is_time_travel,
                tuple(event.dependencies)
            )
            for event in current_timeline.get_all_events()
        )

        if state in visited:
            continue

        visited.add(state)
        explored += 1

        if is_consistent(current_timeline):
            return {
                "repaired_timeline": current_timeline,
                "repair_operations": applied,
                "total_cost": cost,
                "explored_timelines": explored,
                "repair_found": True
            }

        for index in range(start_index, len(repair_operations)):
            operation = repair_operations[index]
            new_timeline = deepcopy(current_timeline)

            if not apply_repair(new_timeline, operation):
                continue

            new_applied = applied + [operation]

            heapq.heappush(
                queue,
                (
                    cost + operation.cost,
                    next(counter),
                    index + 1,
                    new_timeline,
                    new_applied
                )
            )

    return {
        "repaired_timeline": None,
        "repair_operations": [],
        "total_cost": None,
        "explored_timelines": explored,
        "repair_found": False
    }
