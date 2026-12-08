
from collections import deque

from src.algorithms.scc import find_scc


def is_birth_event(event):
    name = getattr(event, "name", "")
    consequences = getattr(event, "consequences", []) or []

    if isinstance(consequences, str):
        consequences = [consequences]

    text = (
        str(name) + " " +
        " ".join(str(item) for item in consequences)
    ).lower()

    birth_keywords = [
        "born",
        "birth",
        "is born",
        "was born"
    ]

    return any(keyword in text for keyword in birth_keywords)


def find_causal_path(graph, start, end):
    queue = deque([start])
    parents = {start: None}

    while queue:
        current = queue.popleft()

        if current == end:
            path = []

            while current is not None:
                path.append(current)
                current = parents[current]

            return list(reversed(path))

        for neighbor in graph.get_neighbors(current):
            if neighbor not in parents:
                parents[neighbor] = current
                queue.append(neighbor)

    return None


def detect_paradoxes(timeline, graph):
    paradoxes = []
    events = timeline.get_all_events()

    for event in events:
        contradicted_event_id = getattr(
            event,
            "contradicts_event_id",
            None
        )

        if not contradicted_event_id:
            continue

        birth_event = next(
            (
                item for item in events
                if item.id == contradicted_event_id
            ),
            None
        )

        if birth_event is None or not is_birth_event(birth_event):
            continue

        travelers = {
            str(entity)
            for entity in (
                getattr(event, "affected_entities", []) or []
            )
            if not str(entity).lower().startswith("ancestor")
        }

        for traveler in travelers:
            valid_travel_events = []

            for travel_event in events:
                if not getattr(travel_event, "is_time_travel", False):
                    continue

                target_event_id = getattr(
                    travel_event,
                    "target_event_id",
                    None
                )

                if target_event_id and target_event_id != event.id:
                    continue

                if traveler not in (
                    getattr(travel_event, "affected_entities", []) or []
                ):
                    continue

                destination_time = getattr(
                    travel_event,
                    "destination_time",
                    None
                )

                if (
                    not isinstance(destination_time, (int, float))
                    or isinstance(destination_time, bool)
                    or destination_time > event.timestamp
                    or destination_time >= birth_event.timestamp
                ):
                    continue

                causal_path = find_causal_path(
                    graph,
                    travel_event.id,
                    event.id
                )

                if causal_path:
                    valid_travel_events.append(
                        (travel_event, causal_path)
                    )

            if not valid_travel_events:
                continue

            travel_event, causal_path = max(
                valid_travel_events,
                key=lambda item: item[0].timestamp
            )

            paradoxes.append({
                "type": "Grandfather paradox",
                "events": [
                    birth_event.id,
                    travel_event.id,
                    event.id
                ],
                "responsible_dependency": (
                    f"Causal path: {' -> '.join(causal_path)}; "
                    f"{event.id} contradicts {birth_event.id}"
                ),
                "description": (
                    f"{traveler} travels to the past and changes "
                    "an event that contradicts "
                    f"{birth_event.id}, "
                    "the event that establishes the traveler's birth."
                )
            })

    for component in find_scc(graph):
        if len(component) > 1 or (
            component and graph.has_edge(
                component[0],
                component[0]
            )
        ):
            paradoxes.append({
                "type": "Causal cycle",
                "events": component,
                "responsible_dependency": "Circular graph dependency",
                "description": (
                    "A causal dependency cycle was detected."
                )
            })

    return paradoxes
