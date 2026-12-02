
class TimelineModel:

    def __init__(self, name):
        self.name = name
        self.events = {}

    def add_event(self, event):
        self.events[event.id] = event

    def get_event(self, event_id):
        return self.events.get(event_id)

    def get_all_events(self):
        return list(self.events.values())

    def get_event_count(self):
        return len(self.events)

    def event_exists(self, event_id):
        return event_id in self.events

