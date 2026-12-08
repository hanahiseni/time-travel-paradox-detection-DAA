
import unittest

from src.models.event import Event
from src.models.timeline_model import TimelineModel
from src.models.time_travel_operation import TimeTravelOperation

from src.algorithms.timeline_repair import (
    build_graph,
    remove_dependent_events,
    mark_operation_applied,
    apply_repair,
    is_consistent,
    find_minimum_repair
)


class TestTimelineRepair(unittest.TestCase):

    def create_event(
        self,
        event_id,
        timestamp,
        dependencies=None,
        is_time_travel=False
    ):
        return Event(
            id=event_id,
            name=f"Event {event_id}",
            timestamp=timestamp,
            dependencies=dependencies or [],
            is_time_travel=is_time_travel
        )

    def create_timeline(self, events):
        timeline = TimelineModel("Test Timeline")

        for event in events:
            timeline.add_event(event)

        return timeline

    def test_build_graph(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900),
            self.create_event("E2", 1950, ["E1"]),
            self.create_event("E3", 2000, ["E2"])
        ])

        graph = build_graph(timeline)

        self.assertEqual(graph.get_node_count(), 3)
        self.assertTrue(graph.has_edge("E1", "E2"))
        self.assertTrue(graph.has_edge("E2", "E3"))

    def test_build_graph_ignores_missing_dependencies(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900, ["E99"])
        ])

        graph = build_graph(timeline)

        self.assertEqual(graph.get_node_count(), 1)
        self.assertEqual(graph.get_edge_count(), 0)

    def test_remove_dependent_events(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900),
            self.create_event("E2", 1950, ["E1"]),
            self.create_event("E3", 2000, ["E2"]),
            self.create_event("E4", 2100)
        ])

        result = remove_dependent_events(timeline, "E1")

        self.assertTrue(result)
        self.assertEqual(
            {event.id for event in timeline.get_all_events()},
            {"E4"}
        )

    def test_mark_operation_applied(self):
        timeline = TimelineModel("Test Timeline")

        operation1 = TimeTravelOperation(
            "OP1", "remove", "E1", 5
        )
        operation2 = TimeTravelOperation(
            "OP2", "remove", "E2", 3
        )

        timeline.add_time_travel_operation(operation1)
        timeline.add_time_travel_operation(operation2)

        mark_operation_applied(timeline, operation1)

        remaining = timeline.get_time_travel_operations()

        self.assertEqual(len(remaining), 1)
        self.assertEqual(remaining[0].operation_id, "OP2")

    def test_apply_remove_operation(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900),
            self.create_event("E2", 1950, ["E1"])
        ])

        operation = TimeTravelOperation(
            "OP1", "remove", "E1", 5
        )

        result = apply_repair(timeline, operation)

        self.assertTrue(result)
        self.assertEqual(timeline.get_event_count(), 0)

    def test_apply_modify_operation(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900)
        ])

        operation = TimeTravelOperation(
            "OP1",
            "modify",
            "E1",
            4,
            modifications={"name": "Modified Event"}
        )

        result = apply_repair(timeline, operation)

        self.assertTrue(result)
        self.assertEqual(
            timeline.get_event("E1").name,
            "Modified Event"
        )

    def test_apply_delay_operation(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900)
        ])

        operation = TimeTravelOperation(
            "OP1",
            "delay",
            "E1",
            3,
            new_timestamp=1950
        )

        result = apply_repair(timeline, operation)

        self.assertTrue(result)
        self.assertEqual(
            timeline.get_event("E1").timestamp,
            1950
        )

    def test_apply_delay_without_timestamp(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900)
        ])

        operation = TimeTravelOperation(
            "OP1", "delay", "E1", 3
        )

        result = apply_repair(timeline, operation)

        self.assertFalse(result)
        self.assertEqual(
            timeline.get_event("E1").timestamp,
            1900
        )

    def test_apply_prevent_operation(self):
        timeline = self.create_timeline([
            self.create_event(
                "E1", 2000, is_time_travel=True
            ),
            self.create_event("E2", 1990, ["E1"])
        ])

        operation = TimeTravelOperation(
            "OP1", "prevent", "E1", 7
        )

        result = apply_repair(timeline, operation)

        self.assertTrue(result)
        self.assertEqual(timeline.get_event_count(), 0)

    def test_prevent_non_time_travel_event(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900)
        ])

        operation = TimeTravelOperation(
            "OP1", "prevent", "E1", 7
        )

        result = apply_repair(timeline, operation)

        self.assertFalse(result)
        self.assertTrue(timeline.event_exists("E1"))

    def test_remove_nonexistent_event(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900)
        ])

        operation = TimeTravelOperation(
            "OP1", "remove", "E99", 5
        )

        result = apply_repair(timeline, operation)

        self.assertFalse(result)
        self.assertEqual(timeline.get_event_count(), 1)

    def test_is_consistent(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900),
            self.create_event("E2", 1950, ["E1"])
        ])

        self.assertTrue(is_consistent(timeline))

    def test_is_not_consistent_with_cycle(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900, ["E2"]),
            self.create_event("E2", 1950, ["E1"])
        ])

        self.assertFalse(is_consistent(timeline))

    def test_find_minimum_repair(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900, ["E2"]),
            self.create_event("E2", 1950, ["E1"])
        ])

        operations = [
            TimeTravelOperation(
                "OP1", "remove", "E1", 5
            ),
            TimeTravelOperation(
                "OP2", "remove", "E2", 2
            )
        ]

        result = find_minimum_repair(
            timeline,
            operations
        )

        self.assertTrue(result["repair_found"])
        self.assertEqual(result["total_cost"], 2)
        self.assertEqual(len(result["repair_operations"]), 1)
        self.assertEqual(
            result["repair_operations"][0].operation_id,
            "OP2"
        )
        self.assertTrue(
            is_consistent(result["repaired_timeline"])
        )

    def test_find_minimum_repair_when_already_consistent(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900),
            self.create_event("E2", 1950, ["E1"])
        ])

        result = find_minimum_repair(timeline, [])

        self.assertTrue(result["repair_found"])
        self.assertEqual(result["total_cost"], 0)
        self.assertEqual(result["repair_operations"], [])

    def test_find_minimum_repair_without_solution(self):
        timeline = self.create_timeline([
            self.create_event("E1", 1900, ["E2"]),
            self.create_event("E2", 1950, ["E1"])
        ])

        result = find_minimum_repair(
            timeline,
            [],
            max_states=10
        )

        self.assertFalse(result["repair_found"])
        self.assertIsNone(result["repaired_timeline"])
        self.assertIsNone(result["total_cost"])

class TestTimeTravelOperationValidation(unittest.TestCase):

    def test_negative_cost(self):
        with self.assertRaises(ValueError):
            TimeTravelOperation("OP1", "remove", "E1", -5)

    def test_boolean_cost(self):
        with self.assertRaises(ValueError):
            TimeTravelOperation("OP1", "remove", "E1", True)

    def test_string_cost(self):
        with self.assertRaises(ValueError):
            TimeTravelOperation("OP1", "remove", "E1", "5")

    def test_nan_cost(self):
        with self.assertRaises(ValueError):
            TimeTravelOperation("OP1", "remove", "E1", float("nan"))

    def test_infinite_cost(self):
        with self.assertRaises(ValueError):
            TimeTravelOperation("OP1", "remove", "E1", float("inf"))

    def test_valid_zero_cost(self):
        operation = TimeTravelOperation("OP1", "remove", "E1", 0)
        self.assertEqual(operation.cost, 0)

if __name__ == "__main__":
    unittest.main()
