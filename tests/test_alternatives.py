
import unittest

from src.models.event import Event
from src.models.timeline_model import TimelineModel
from src.algorithms.alternative_timelines import generate_alternative_timelines


class TestAlternativeTimelines(unittest.TestCase):

    def create_timeline(self):
        timeline = TimelineModel("Test Timeline")

        timeline.add_event(Event(
            id="E1",
            name="First event",
            timestamp=2000
        ))

        timeline.add_event(Event(
            id="E2",
            name="Second event",
            timestamp=2010,
            dependencies=["E1"]
        ))

        timeline.add_event(Event(
            id="E3",
            name="Third event",
            timestamp=2020,
            dependencies=["E2"]
        ))

        return timeline

    def test_generate_valid_alternatives(self):
        timeline = self.create_timeline()

        alternatives = generate_alternative_timelines(
            timeline,
            max_alternatives=5
        )

        self.assertGreater(len(alternatives), 0)

        for alternative in alternatives:
            self.assertIsNotNone(alternative["order"])

    def test_dependencies_are_preserved(self):
        timeline = self.create_timeline()

        alternatives = generate_alternative_timelines(
            timeline,
            max_alternatives=5
        )

        for alternative in alternatives:
            selected = set(alternative["events"])

            if "E2" in selected:
                self.assertIn("E1", selected)

            if "E3" in selected:
                self.assertIn("E2", selected)

    def test_maximum_alternatives_limit(self):
        timeline = self.create_timeline()

        alternatives = generate_alternative_timelines(
            timeline,
            max_alternatives=1
        )

        self.assertEqual(len(alternatives), 1)

    def test_empty_timeline(self):
        timeline = TimelineModel("Empty Timeline")

        metrics = {}

        alternatives = generate_alternative_timelines(
            timeline,
            max_alternatives=5,
            metrics=metrics
        )

        self.assertEqual(alternatives, [])
        self.assertEqual(metrics["total_combinations"], 1)

    def test_metrics_are_recorded(self):
        timeline = self.create_timeline()

        metrics = {}

        generate_alternative_timelines(
            timeline,
            max_alternatives=5,
            metrics=metrics
        )

        self.assertIn("total_combinations", metrics)
        self.assertIn("examined_combinations", metrics)
        self.assertIn("explored_candidates", metrics)
        self.assertIn("pruned_combinations", metrics)
        self.assertIn("search_limit_reached", metrics)

    def test_cyclic_timelines_are_not_valid_alternatives(self):
        timeline = TimelineModel("Cyclic Timeline")

        timeline.add_event(Event(
            id="E1",
            name="First event",
            timestamp=2000,
            dependencies=["E2"]
        ))

        timeline.add_event(Event(
            id="E2",
            name="Second event",
            timestamp=2010,
            dependencies=["E1"]
        ))

        alternatives = generate_alternative_timelines(
            timeline,
            max_alternatives=10
        )

        for alternative in alternatives:
            selected = set(alternative["events"])
            self.assertFalse(
                {"E1", "E2"}.issubset(selected)
            )

    def test_grandfather_paradox_is_not_valid_alternative(self):
        timeline = TimelineModel("Grandfather Timeline")

        timeline.add_event(Event(
            id="E1",
            name="Traveler is born",
            timestamp=1980
        ))

        timeline.add_event(Event(
            id="E2",
            name="Traveler travels to the past",
            timestamp=2020,
            affected_entities=["Traveler"],
            is_time_travel=True,
            destination_time=1970
        ))

        timeline.add_event(Event(
            id="E3",
            name="Traveler prevents their own birth",
            timestamp=2025,
            affected_entities=["Traveler"],
            dependencies=["E2"],
            contradicts_event_id="E1"
        ))

        alternatives = generate_alternative_timelines(
            timeline,
            max_alternatives=10
        )

        for alternative in alternatives:
            selected = set(alternative["events"])
            self.assertFalse(
                {"E1", "E2", "E3"}.issubset(selected)
            )


if __name__ == "__main__":
    unittest.main()
 