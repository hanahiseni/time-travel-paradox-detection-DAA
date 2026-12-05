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
        consequences = " ".join(event.consequences).lower()

        prevents_birth = (
            "prevented from having a child" in consequences
            or "prevents ancestor from having a child" in consequences
        )

        if not prevents_birth:
            continue

        travelers = [
            entity
            for entity in event.affected_entities
            if not entity.lower().startswith("ancestor")
        ]

        for traveler in travelers:
            birth_events = [
                item for item in events
                if traveler in item.affected_entities
                and item.timestamp > event.timestamp
                and (
                    is_birth_event(item)
                    or not getattr(item, "name", "")
                )
            ]

            travel_events = [
                item for item in events
                if item.is_time_travel
                and traveler in item.affected_entities
            ]

            if birth_events and travel_events:
                birth_event = birth_events[0]
                travel_event = travel_events[0]

                paradoxes.append({
                    "type": "Grandfather paradox",
                    "events": [
                        birth_event.id,
                        travel_event.id,
                        event.id
                    ],
                    "responsible_dependency": (
                        f"{travel_event.id} changes the past "
                        f"and prevents the event {birth_event.id}"
                    ),
                    "description": (
                        f"{traveler} travels to the past and prevents "
                        "an ancestor from having a child, contradicting "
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