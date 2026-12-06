
def is_birth_event(event):
    name = getattr(event, "name", "")
    consequences = getattr(event, "consequences", [])

    text = (
        str(name) + " " + " ".join(consequences)
    ).lower()

    birth_keywords = [
        "born",
        "birth",
        "is born",
        "was born"
    ]

    return any(keyword in text for keyword in birth_keywords)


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

        if birth_event is None:
            continue

        if not is_birth_event(birth_event):
            continue

        travelers = [
            entity
            for entity in event.affected_entities
            if not entity.lower().startswith("ancestor")
        ]

        for traveler in travelers:
            travel_events = [
                item for item in events
                if getattr(item, "is_time_travel", False)
                and traveler in item.affected_entities
            ]

            if not travel_events:
                continue

            valid_travel_events = [
                item for item in travel_events
                if (
                    isinstance(
                        getattr(item, "destination_time", None),
                        (int, float)
                    )
                    and not isinstance(item.destination_time, bool)
                    and item.destination_time <= event.timestamp
                )
            ]

            if not valid_travel_events:
                continue

            travel_event = max(
                valid_travel_events,
                key=lambda item: item.timestamp
            )

            paradoxes.append({
                "type": "Grandfather paradox",
                "events": [
                    birth_event.id,
                    travel_event.id,
                    event.id
                ],
                "responsible_dependency": (
                    f"{travel_event.id} changes the past "
                    f"and contradicts the event {birth_event.id}"
                ),
                "description": (
                    f"{traveler} travels to the past and changes "
                    "an event that contradicts "
                    f"{birth_event.id}, "
                    "the event that establishes the traveler's birth."
                )
            })

    from src.algorithms.scc import find_scc

    for component in find_scc(graph):
        if len(component) > 1 or graph.has_edge(
            component[0], component[0]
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
