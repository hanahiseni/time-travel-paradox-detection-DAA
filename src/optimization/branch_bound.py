
from copy import deepcopy


def get_timeline_state(timeline, remaining_operations):
    events = []

    for event in timeline.get_all_events():
        events.append((
            event.id,
            repr(event.name),
            repr(event.timestamp),
            repr(event.location),
            repr(event.affected_entities),
            repr(event.dependencies),
            repr(event.consequences),
            repr(event.modification_cost),
            repr(event.is_time_travel),
            repr(event.destination_time),
            repr(getattr(event, "contradicts_event_id", None))
        ))

    operations = []

    for operation in timeline.get_time_travel_operations():
        operations.append((
            repr(operation.operation_id),
            repr(operation.operation_type),
            repr(operation.target_event_id),
            repr(operation.cost),
            repr(operation.new_timestamp),
            repr(operation.modifications)
        ))

    return (
        tuple(events),
        tuple(operations),
        tuple(remaining_operations)
    )


def branch_and_bound(
    timeline,
    repair_operations,
    apply_repair,
    is_consistent,
    max_states=1000
):
    best_timeline = None
    best_operations = []
    best_cost = float("inf")

    explored = 0
    pruned = 0
    visited = {}

    search_limit_reached = False

    def search(current_timeline, remaining_indices, current_cost, applied):
        nonlocal best_timeline
        nonlocal best_operations
        nonlocal best_cost
        nonlocal explored
        nonlocal pruned
        nonlocal search_limit_reached

        if current_cost >= best_cost:
            pruned += 1
            return

        if explored >= max_states:
            search_limit_reached = True
            return

        state = get_timeline_state(
            current_timeline,
            remaining_indices
        )

        if state in visited and visited[state] <= current_cost:
            pruned += 1
            return

        visited[state] = current_cost
        explored += 1

        if is_consistent(current_timeline):
            best_timeline = deepcopy(current_timeline)
            best_operations = applied.copy()
            best_cost = current_cost
            return

        for index in remaining_indices:
            operation = repair_operations[index]
            next_cost = current_cost + operation.cost

            if next_cost >= best_cost:
                pruned += 1
                continue

            if explored >= max_states:
                search_limit_reached = True
                return

            new_timeline = deepcopy(current_timeline)

            if not apply_repair(new_timeline, operation):
                continue

            next_remaining = tuple(
                item for item in remaining_indices
                if item != index
            )

            search(
                new_timeline,
                next_remaining,
                next_cost,
                applied + [operation]
            )

    search(
        deepcopy(timeline),
        tuple(range(len(repair_operations))),
        0,
        []
    )

    repair_found = best_timeline is not None

    return {
        "repaired_timeline": best_timeline,
        "repair_operations": best_operations,
        "total_cost": best_cost if repair_found else None,
        "explored_timelines": explored,
        "repair_found": repair_found,
        "pruned_states": pruned,
        "search_limit_reached": search_limit_reached,
        "optimality_proven": not search_limit_reached
    }
