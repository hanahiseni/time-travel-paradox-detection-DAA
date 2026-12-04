
def detect_paradoxes(timeline, graph):
    paradoxes = []

    events = timeline.get_all_events()

    for event in events:
        consequences = " ".join(event.consequences).lower()

        if (
            "prevented from having a child" in consequences
            or "prevents ancestor from having a child" in consequences
        ):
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
                ]

                travel_events = [
                    item for item in events
                    if item.is_time_travel
                    and traveler in item.affected_entities
                ]

                if birth_events and travel_events:
                    paradoxes.append({
                        "type": "Grandfather paradox",
                        "events": [
                            birth_events[0].id,
                            travel_events[0].id,
                            event.id
                        ],
                        "responsible_dependency": (
                            f"{travel_events[0].id} changes the past "
                            f"and prevents the event {birth_events[0].id}"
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
