
import unittest

from src.models.event import Event
from src.models.timeline_model import TimelineModel
from src.models.time_travel_operation import TimeTravelOperation
from src.algorithms.graph import Graph
from src.algorithms.timeline_validation import validate_timeline


class TestTimelineValidation(unittest.TestCase):

    def create_event(
        self,
        event_id,
        timestamp,
        dependencies=None,
        is_time_travel=False,
        destination_time=None
    ):
        return Event(
            id=event_id,
            name=f"Event {event_id}",
            timestamp=timestamp,
            dependencies=dependencies or [],
            is_time_travel=is_time_travel,
            destination_time=destination_time
        )

    def create_timeline(self, events):
        timeline = TimelineModel("Test Timeline")

        for event in events:
            timeline.add_event(event)

        return timeline

    def build_graph(self, timeline):
        graph = Graph()

        for event in timeline.get_all_events():
            graph.add_node(event.id)

        for event in timeline.get_all_events():
            for dependency in event.dependencies:
                if timeline.event_exists(dependency):
                    graph.add_edge(dependency, event.id)

        return graph

    def test_empty_timeline(self):
        timeline = self.create_timeline([])

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertTrue(result["is_valid"])
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["valid_order"], [])

    def test_valid_timeline(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900),
            self.create_event("E2", 1950, ["E1"]),
            self.create_event("E3", 2000, ["E2"])
        ])

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertTrue(result["is_valid"])
        self.assertEqual(result["valid_order"], ["E1", "E2", "E3"])

    def test_invalid_string_timestamp(self):
        timeline = self.create_timeline([
            self.create_event("E1", "1900")
        ])

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertFalse(result["is_valid"])
        self.assertTrue(result["errors"])

    def test_invalid_boolean_timestamp(self):
        timeline = self.create_timeline([
            self.create_event("E1", True)
        ])

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertFalse(result["is_valid"])

    def test_time_travel_without_destination_time(self):
        timeline = self.create_timeline([
            self.create_event(
                "E1",
                2000,
                is_time_travel=True
            )
        ])

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertFalse(result["is_valid"])

    def test_destination_time_for_non_time_travel_event(self):
        timeline = self.create_timeline([
            self.create_event(
                "E1",
                2000,
                destination_time=1900
            )
        ])

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertFalse(result["is_valid"])

    def test_missing_dependency(self):
        timeline = self.create_timeline([
            self.create_event("E1", 2000, ["E99"])
        ])

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertFalse(result["is_valid"])
        self.assertTrue(
            any("missing event" in error for error in result["errors"])
        )

    def test_event_before_dependency(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1950),
            self.create_event("E2", 1900, ["E1"])
        ])

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertFalse(result["is_valid"])

    def test_causal_cycle(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900, ["E2"]),
            self.create_event("E2", 2000, ["E1"])
        ])

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertFalse(result["is_valid"])
        self.assertIsNone(result["valid_order"])

    def test_operation_targets_missing_event(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900)
        ])

        timeline.add_time_travel_operation(
            TimeTravelOperation(
                "OP1", "remove", "E99", 5
            )
        )

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertFalse(result["is_valid"])

    def test_delay_operation_without_valid_timestamp(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900)
        ])

        timeline.add_time_travel_operation(
            TimeTravelOperation(
                "OP1",
                "delay",
                "E1",
                5,
                new_timestamp="1950"
            )
        )

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertFalse(result["is_valid"])

    def test_prevent_operation_for_non_time_travel_event(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900)
        ])

        timeline.add_time_travel_operation(
            TimeTravelOperation(
                "OP1", "prevent", "E1", 5
            )
        )

        result = validate_timeline(
            timeline,
            self.build_graph(timeline)
        )

        self.assertFalse(result["is_valid"])


if __name__ == "__main__":
    unittest.main()
 