
class Event:

    def __init__(
        self,
        id,
        name,
        timestamp,
        location="",
        affected_entities=None,
        dependencies=None,
        consequences=None,
        modification_cost=1,
        is_time_travel=False,
        destination_time=None,
        contradicts_event_id=None,
        target_event_id=None
    ):
        self.id = id
        self.name = name
        self.timestamp = timestamp
        self.location = location

        self.affected_entities = (
            affected_entities if affected_entities is not None else []
        )
        self.dependencies = (
            dependencies if dependencies is not None else []
        )
        self.consequences = (
            consequences if consequences is not None else []
        )

        self.modification_cost = modification_cost
        self.is_time_travel = is_time_travel
        self.destination_time = destination_time
        self.target_event_id = target_event_id
        self.contradicts_event_id = contradicts_event_id
