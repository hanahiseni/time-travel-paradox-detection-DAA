
class TimelineModel:

    def __init__(self, name, max_alternative_timelines=5):
        self.name = name
        self.max_alternative_timelines = max_alternative_timelines
        self.events = {}
        self.time_travel_operations = []

    def add_event(self, event):
        if event.id in self.events:
            raise ValueError("Event already exists")

        self.events[event.id] = event

    def get_event(self, event_id):
        return self.events.get(event_id)

    def get_all_events(self):
        return list(self.events.values())

    def remove_event(self, event_id):
        if event_id not in self.events:
            return False

        del self.events[event_id]
        return True

    def update_event(self, event_id, **updates):
        event = self.get_event(event_id)

        if event is None:
            return False

        for attribute, value in updates.items():
            if not hasattr(event, attribute):
                raise ValueError(f"Invalid event attribute: {attribute}")

            setattr(event, attribute, value)

        return True

    def event_exists(self, event_id):
        return event_id in self.events

    def get_event_count(self):
        return len(self.events)

    def add_time_travel_operation(self, operation):
        self.time_travel_operations.append(operation)

    def get_time_travel_operations(self):
        return self.time_travel_operations.copy()
