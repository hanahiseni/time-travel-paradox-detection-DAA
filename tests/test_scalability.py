
import unittest

from src.models.event import Event
from src.models.timeline_model import TimelineModel
from src.algorithms.alternative_timelines import generate_alternative_timelines


class TestScalability(unittest.TestCase):

    def test_fifty_event_timeline(self):
        timeline = TimelineModel("50 Event Timeline")

        for i in range(1, 51):
            dependencies = []

            if i > 1:
                dependencies = [f"E{i - 1}"]

            timeline.add_event(Event(
                id=f"E{i}",
                name=f"Event {i}",
                timestamp=2000 + i,
                dependencies=dependencies
            ))

        metrics = {}

        alternatives = generate_alternative_timelines(
            timeline,
            max_alternatives=5,
            metrics=metrics
        )

        self.assertEqual(timeline.get_event_count(), 50)
        self.assertEqual(metrics["total_combinations"], 2 ** 50)
        self.assertEqual(len(alternatives), 5)
        self.assertTrue(metrics["search_limit_reached"])

        for alternative in alternatives:
            self.assertIsNotNone(alternative["order"])


if __name__ == "__main__":
    unittest.main()
