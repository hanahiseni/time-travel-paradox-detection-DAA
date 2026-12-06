
import unittest

from src.models.event import Event
from src.models.timeline_model import TimelineModel
from src.models.time_travel_operation import TimeTravelOperation
from src.optimization.branch_bound import get_timeline_state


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


if __name__ == "__main__":
    unittest.main()
