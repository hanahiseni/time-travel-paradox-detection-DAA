
import unittest
from types import SimpleNamespace

from src.algorithms.graph import Graph
from src.algorithms.paradox_detection import detect_paradoxes
from src.algorithms.paradox_analysis import analyze_paradoxes


class TestParadoxDetection(unittest.TestCase):

    def create_event(
        self,
        event_id,
        timestamp,
        affected_entities=None,
        consequences=None,
        is_time_travel=False,
        name="",
        contradicts_event_id=None,
        target_event_id=None,
        destination_time=None
    ):
        return SimpleNamespace(
            id=event_id,
            name=name,
            timestamp=timestamp,
            affected_entities=affected_entities or [],
            consequences=consequences or [],
            is_time_travel=is_time_travel,
            contradicts_event_id=contradicts_event_id,
            destination_time=destination_time,
            target_event_id=target_event_id
        )

    def create_timeline(self, events):
        return SimpleNamespace(get_all_events=lambda: events)

    def test_no_paradoxes(self):
        events = [
            self.create_event("E1", 1900),
            self.create_event("E2", 1950)
        ]

        graph = Graph()
        graph.add_edge("E1", "E2")

        paradoxes = detect_paradoxes(
            self.create_timeline(events),
            graph
        )

        self.assertEqual(paradoxes, [])

    def test_detect_grandfather_paradox(self):
        events = [
            self.create_event(
                "E1",
                2000,
                affected_entities=["Traveler"],
                name="Traveler is born"
            ),
            self.create_event(
                "E2",
                1990,
                affected_entities=["Traveler"],
                is_time_travel=True,
                destination_time=1990,
                name="Traveler travels to the past"
            ),
            self.create_event(
                "E3",
                1995,
                affected_entities=["Traveler", "Ancestor"],
                consequences=[
                    "Prevents ancestor from having a child"
                ],
                name="Traveler changes the past",
                contradicts_event_id="E1"
            )
        ]

        graph = Graph()
        graph.add_edge("E2", "E3")

        paradoxes = detect_paradoxes(
            self.create_timeline(events),
            graph
        )

        self.assertEqual(len(paradoxes), 1)
        self.assertEqual(
            paradoxes[0]["type"],
            "Grandfather paradox"
        )
        self.assertEqual(
            paradoxes[0]["events"],
            ["E1", "E2", "E3"]
        )

    def test_detect_correct_travel_event_with_multiple_trips(self):
        events = [
            self.create_event(
                "E1",
                2000,
                name="Traveler is born"
            ),
            self.create_event(
                "E2",
                1980,
                affected_entities=["Traveler"],
                is_time_travel=True,
                destination_time=1980,
                name="Traveler travels to 1980"
            ),
            self.create_event(
                "E3",
                1990,
                affected_entities=["Traveler"],
                is_time_travel=True,
                destination_time=1990,
                name="Traveler travels to 1990"
            ),
            self.create_event(
                "E4",
                1995,
                affected_entities=["Traveler"],
                name="Traveler changes the past",
                contradicts_event_id="E1"
            )
        ]

        graph = Graph()
        graph.add_edge("E3", "E4")

        paradoxes = detect_paradoxes(
            self.create_timeline(events),
            graph
        )

        self.assertEqual(len(paradoxes), 1)
        self.assertEqual(
            paradoxes[0]["events"],
            ["E1", "E3", "E4"]
        )

    def test_detect_paradox_with_matching_target(self):
        events = [
            self.create_event(
                "E1",
                2000,
                name="Traveler is born"
            ),
            self.create_event(
                "E2",
                1990,
                affected_entities=["Traveler"],
                is_time_travel=True,
                destination_time=1990,
                target_event_id="E3"
            ),
            self.create_event(
                "E3",
                1995,
                affected_entities=["Traveler"],
                name="Traveler changes the past",
                contradicts_event_id="E1"
            )
        ]

        graph = Graph()
        graph.add_edge("E2", "E3")

        paradoxes = detect_paradoxes(
            self.create_timeline(events),
            graph
        )

        self.assertEqual(len(paradoxes), 1)
        self.assertEqual(
            paradoxes[0]["events"],
            ["E1", "E2", "E3"]
        )

    def test_ignore_travel_event_with_different_target(self):
        events = [
            self.create_event(
                "E1",
                2000,
                name="Traveler is born"
            ),
            self.create_event(
                "E2",
                1990,
                affected_entities=["Traveler"],
                is_time_travel=True,
                destination_time=1990,
                target_event_id="E4"
            ),
            self.create_event(
                "E3",
                1995,
                affected_entities=["Traveler"],
                name="Traveler changes the past",
                contradicts_event_id="E1"
            )
        ]

        graph = Graph()
        graph.add_edge("E2", "E3")

        paradoxes = detect_paradoxes(
            self.create_timeline(events),
            graph
        )

        self.assertEqual(paradoxes, [])

    def test_detect_causal_cycle(self):
        graph = Graph()
        graph.add_edge("E1", "E2")
        graph.add_edge("E2", "E1")

        paradoxes = detect_paradoxes(
            self.create_timeline([]),
            graph
        )

        self.assertTrue(
            any(p["type"] == "Causal cycle" for p in paradoxes)
        )

    def test_detect_self_loop(self):
        graph = Graph()
        graph.add_edge("E1", "E1")

        paradoxes = detect_paradoxes(
            self.create_timeline([]),
            graph
        )

        self.assertTrue(
            any(p["type"] == "Causal cycle" for p in paradoxes)
        )


class TestParadoxAnalysis(unittest.TestCase):

    def test_no_cycles(self):
        graph = Graph()
        graph.add_edge("E1", "E2")
        graph.add_edge("E2", "E3")

        paradoxes = analyze_paradoxes(graph)

        self.assertEqual(paradoxes, [])

    def test_analyze_multiple_node_cycle(self):
        graph = Graph()
        graph.add_edge("E1", "E2")
        graph.add_edge("E2", "E1")

        paradoxes = analyze_paradoxes(graph)

        self.assertEqual(len(paradoxes), 1)
        self.assertEqual(
            set(paradoxes[0]["events"]),
            {"E1", "E2"}
        )
        self.assertEqual(
            set(paradoxes[0]["dependencies"]),
            {("E1", "E2"), ("E2", "E1")}
        )

    def test_analyze_self_loop(self):
        graph = Graph()
        graph.add_edge("E1", "E1")

        paradoxes = analyze_paradoxes(graph)

        self.assertEqual(len(paradoxes), 1)
        self.assertEqual(paradoxes[0]["events"], ["E1"])
        self.assertEqual(
            paradoxes[0]["dependencies"],
            [("E1", "E1")]
        )

    def test_analyze_multiple_cycles(self):
        graph = Graph()
        graph.add_edge("E1", "E2")
        graph.add_edge("E2", "E1")
        graph.add_edge("E3", "E4")
        graph.add_edge("E4", "E3")

        paradoxes = analyze_paradoxes(graph)

        self.assertEqual(len(paradoxes), 2)


if __name__ == "__main__":
    unittest.main()
