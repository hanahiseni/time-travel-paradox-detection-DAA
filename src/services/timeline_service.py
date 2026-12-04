from src.algorithms.graph import Graph


class TimelineService:

    def build_graph(self, timeline):
        graph = Graph()

        for event in timeline.get_all_events():
            graph.add_node(event.id)

        for event in timeline.get_all_events():
            for dependency in event.dependencies:
                if timeline.event_exists(dependency):
                    graph.add_edge(dependency, event.id)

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
                    "location": event.location
                }
                for event in timeline.get_all_events()
            ]
        }