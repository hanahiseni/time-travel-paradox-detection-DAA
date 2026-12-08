
from src.algorithms.graph import Graph


class TimelineService:

    def build_graph(self, timeline):
        graph = Graph()
        events = timeline.get_all_events()

        for event in events:
            graph.add_node(event.id)

        for event in events:
            for dependency in event.dependencies:
                if timeline.event_exists(dependency):
                    graph.add_edge(dependency, event.id)

            if event.is_time_travel and event.target_event_id:
                if timeline.event_exists(event.target_event_id):
                    graph.add_edge(event.id, event.target_event_id)

        return graph

    def get_timeline_summary(self, timeline):
        return {
            "timeline_name": timeline.name,
            "total_events": timeline.get_event_count(),
            "total_operations": len(
                timeline.get_time_travel_operations()
            ),
            "events": [
                {
                    "id": event.id,
                    "name": event.name,
                    "timestamp": event.timestamp,
                    "location": event.location,
                    "is_time_travel": event.is_time_travel,
                    "destination_time": event.destination_time,
                    "target_event_id": event.target_event_id,
                    "dependencies": event.dependencies
                }
                for event in timeline.get_all_events()
            ]
        }
 