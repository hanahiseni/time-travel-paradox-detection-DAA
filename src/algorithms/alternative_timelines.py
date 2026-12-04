
from copy import deepcopy

from src.algorithms.graph import Graph
from src.algorithms.cycle_detection import detect_cycle
from src.algorithms.topological_sort import topological_sort
from src.algorithms.timeline_validation import validate_timeline
from src.algorithms.paradox_detection import detect_paradoxes


def generate_alternative_timelines(
    timeline,
    max_alternatives,
    metrics=None
):
    alternatives = []
    events = timeline.get_all_events()

    total_combinations = 2 ** len(events)

    explored_candidates = 0
    examined_combinations = 0
    pruned_combinations = 0
    skipped_due_to_limit = 0
    ignored_combinations = 0

    search_limit_reached = False

    original_ids = {
        event.id for event in events
    }

    def explore(index, selected_ids, excluded_ids):
        nonlocal explored_candidates
        nonlocal examined_combinations
        nonlocal pruned_combinations
        nonlocal skipped_due_to_limit
        nonlocal ignored_combinations
        nonlocal search_limit_reached

        if len(alternatives) >= max_alternatives:
            skipped_due_to_limit += (
                2 ** (len(events) - index)
            )
            search_limit_reached = True
            return

        if index == len(events):
            examined_combinations += 1

            if not selected_ids or selected_ids == original_ids:
                ignored_combinations += 1
                return

            explored_candidates += 1

            candidate = deepcopy(timeline)

            for event in candidate.get_all_events():
                if event.id not in selected_ids:
                    candidate.remove_event(event.id)

            candidate.time_travel_operations = []

            graph = Graph()

            for event in candidate.get_all_events():
                graph.add_node(event.id)

            for event in candidate.get_all_events():
                for dependency in event.dependencies:
                    if candidate.event_exists(dependency):
                        graph.add_edge(dependency, event.id)

            validation = validate_timeline(candidate, graph)
            paradoxes = detect_paradoxes(candidate, graph)

            if (
                validation["is_valid"]
                and not detect_cycle(graph)
                and not paradoxes
            ):
                alternatives.append({
                    "timeline_name": candidate.name,
                    "events": [
                        event.id
                        for event in candidate.get_all_events()
                    ],
                    "order": topological_sort(graph)
                })

            return

        current_event = events[index]

        dependencies_excluded = any(
            dependency in excluded_ids
            for dependency in current_event.dependencies
        )

        if dependencies_excluded:
            pruned_combinations += (
                2 ** (len(events) - index - 1)
            )
        else:
            explore(
                index + 1,
                selected_ids | {current_event.id},
                excluded_ids
            )

        explore(
            index + 1,
            selected_ids,
            excluded_ids | {current_event.id}
        )

    if max_alternatives > 0 and events:
        explore(0, set(), set())
    else:
        skipped_due_to_limit = total_combinations
        search_limit_reached = max_alternatives <= 0

    if metrics is not None:
        not_explored = (
            pruned_combinations + skipped_due_to_limit
        )

        metrics.update({
            "total_combinations": total_combinations,
            "examined_combinations": examined_combinations,
            "explored_candidates": explored_candidates,
            "ignored_combinations": ignored_combinations,
            "pruned_combinations": pruned_combinations,
            "skipped_due_to_limit": skipped_due_to_limit,
            "not_explored_combinations": not_explored,
            "pruning_percentage": (
                pruned_combinations / total_combinations * 100
            ),
            "search_space_reduction_percentage": (
                not_explored / total_combinations * 100
            ),
            "search_limit_reached": search_limit_reached
        })

    return alternatives
