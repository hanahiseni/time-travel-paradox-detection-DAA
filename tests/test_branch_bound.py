
import unittest

from src.models.event import Event
from src.models.timeline_model import TimelineModel
from src.models.time_travel_operation import TimeTravelOperation
from src.optimization.branch_bound import get_timeline_state
from src.optimization.branch_bound import branch_and_bound

class TestTimelineState(unittest.TestCase):

    def create_timeline(self, contradicts_event_id=None):
        timeline = TimelineModel("Test Timeline")

        timeline.add_event(Event(
            id="E1",
            name="Traveler is born",
            timestamp=2000,
            contradicts_event_id=contradicts_event_id
        ))

        return timeline

    def test_same_timeline_has_same_state(self):
        timeline = self.create_timeline("E2")

        self.assertEqual(
            get_timeline_state(timeline, 0),
            get_timeline_state(timeline, 0)
        )

    def test_contradicted_event_is_part_of_state(self):
        first_timeline = self.create_timeline("E2")
        second_timeline = self.create_timeline("E3")

        self.assertNotEqual(
            get_timeline_state(first_timeline, 0),
            get_timeline_state(second_timeline, 0)
        )

    def test_remaining_operations_are_part_of_state(self):
        first_timeline = self.create_timeline()
        second_timeline = self.create_timeline()

        first_timeline.add_time_travel_operation(
            TimeTravelOperation("OP1", "remove", "E1", 5)
        )

        second_timeline.add_time_travel_operation(
            TimeTravelOperation("OP2", "remove", "E1", 5)
        )

        self.assertNotEqual(
            get_timeline_state(first_timeline, 0),
            get_timeline_state(second_timeline, 0)
        )

    def test_operation_parameters_are_part_of_state(self):
        first_timeline = self.create_timeline()
        second_timeline = self.create_timeline()

        first_timeline.add_time_travel_operation(
            TimeTravelOperation(
                "OP1",
                "modify",
                "E1",
                5,
                modifications={"name": "First"}
            )
        )

        second_timeline.add_time_travel_operation(
            TimeTravelOperation(
                "OP1",
                "modify",
                "E1",
                5,
                modifications={"name": "Second"}
            )
        )

        self.assertNotEqual(
            get_timeline_state(first_timeline, 0),
            get_timeline_state(second_timeline, 0)
        )

class TestBranchAndBound(unittest.TestCase):

    def create_timeline(self):
        timeline = TimelineModel("Test Timeline")

        timeline.add_event(Event(
            id="E1",
            name="Unresolved event",
            timestamp=2000
        ))

        return timeline

    def apply_test_repair(self, timeline, operation):
        if operation.target_event_id != "E1":
            return False

        for event in timeline.get_all_events():
            if event.id == "E1":
                event.name = "Fixed event"
                return True

        return False

    def is_test_consistent(self, timeline):
        return any(
            event.name == "Fixed event"
            for event in timeline.get_all_events()
        )

    def test_finds_minimum_cost_repair(self):
        timeline = self.create_timeline()

        operations = [
            TimeTravelOperation("OP1", "modify", "E1", 10),
            TimeTravelOperation("OP2", "modify", "E1", 3)
        ]

        result = branch_and_bound(
            timeline,
            operations,
            self.apply_test_repair,
            self.is_test_consistent
        )

        self.assertTrue(result["repair_found"])
        self.assertEqual(result["total_cost"], 3)
        self.assertEqual(
            result["repair_operations"][0].operation_id,
            "OP2"
        )
        self.assertTrue(result["optimality_proven"])

    def test_no_repair_solution(self):
        timeline = self.create_timeline()

        result = branch_and_bound(
            timeline,
            [],
            self.apply_test_repair,
            self.is_test_consistent
        )

        self.assertFalse(result["repair_found"])
        self.assertIsNone(result["total_cost"])
        self.assertTrue(result["optimality_proven"])

    def test_search_limit(self):
        timeline = self.create_timeline()

        operations = [
            TimeTravelOperation("OP1", "modify", "E1", 3)
        ]

        result = branch_and_bound(
            timeline,
            operations,
            self.apply_test_repair,
            self.is_test_consistent,
            max_states=1
        )

        self.assertTrue(result["search_limit_reached"])
        self.assertFalse(result["optimality_proven"])

if __name__ == "__main__":
    unittest.main()
