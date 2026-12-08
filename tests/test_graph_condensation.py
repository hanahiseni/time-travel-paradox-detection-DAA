import unittest

from src.algorithms.graph import Graph
from src.algorithms.graph_condensation import build_condensation_graph
from src.algorithms.cycle_detection import detect_cycle


class TestGraphCondensation(unittest.TestCase):

    def test_condensation_merges_strongly_connected_components(self):
        graph = Graph()

        graph.add_edge("A", "B")
        graph.add_edge("B", "A")
        graph.add_edge("B", "C")
        graph.add_edge("C", "D")
        graph.add_edge("D", "C")
        graph.add_edge("D", "E")

        condensed, component_map, components = build_condensation_graph(graph)

        self.assertEqual(len(components), 3)
        self.assertEqual(len(set(component_map.values())), 3)
        self.assertEqual(condensed.get_node_count(), 3)
        self.assertEqual(condensed.get_edge_count(), 2)

        self.assertEqual(
            component_map["A"],
            component_map["B"]
        )

        self.assertEqual(
            component_map["C"],
            component_map["D"]
        )

        self.assertNotEqual(
            component_map["A"],
            component_map["C"]
        )

        self.assertFalse(detect_cycle(condensed))

    def test_condensation_without_cycles(self):
        graph = Graph()

        graph.add_edge("A", "B")
        graph.add_edge("B", "C")

        condensed, component_map, components = build_condensation_graph(graph)

        self.assertEqual(len(components), 3)
        self.assertEqual(condensed.get_node_count(), 3)
        self.assertEqual(condensed.get_edge_count(), 2)
        self.assertFalse(detect_cycle(condensed))

    def test_condensation_with_self_loop(self):
        graph = Graph()

        graph.add_edge("A", "A")
        graph.add_edge("A", "B")

        condensed, component_map, components = build_condensation_graph(graph)

        self.assertEqual(len(components), 2)
        self.assertEqual(component_map["A"], component_map["A"])
        self.assertNotEqual(component_map["A"], component_map["B"])
        self.assertFalse(detect_cycle(condensed))


if __name__ == "__main__":
    unittest.main()