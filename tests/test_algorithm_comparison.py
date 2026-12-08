
import unittest

from src.algorithms.graph import Graph
from src.algorithms.algorithm_comparison import compare_algorithms


class TestAlgorithmComparison(unittest.TestCase):

    def create_graph(self):
        graph = Graph()

        graph.add_edge("A", "B")
        graph.add_edge("B", "C")
        graph.add_edge("A", "C")

        return graph

    def test_all_algorithms_are_compared(self):
        graph = self.create_graph()

        results = compare_algorithms(graph)

        self.assertIn("DFS Cycle Detection", results)
        self.assertIn("Topological Sort", results)
        self.assertIn("Tarjan SCC", results)

    def test_execution_times_are_non_negative(self):
        graph = self.create_graph()

        results = compare_algorithms(graph)

        for result in results.values():
            self.assertGreaterEqual(result["execution_time"], 0)

    def test_complexities_are_recorded(self):
        graph = self.create_graph()

        results = compare_algorithms(graph)

        for result in results.values():
            self.assertEqual(result["time_complexity"], "O(V + E)")
            self.assertEqual(result["space_complexity"], "O(V)")

    def test_repetitions_are_recorded(self):
        graph = self.create_graph()

        results = compare_algorithms(graph, repetitions=5)

        for result in results.values():
            self.assertEqual(result["repetitions"], 5)

    def test_invalid_repetitions(self):
        graph = self.create_graph()

        with self.assertRaises(ValueError):
            compare_algorithms(graph, repetitions=0)

        with self.assertRaises(ValueError):
            compare_algorithms(graph, repetitions=-1)


if __name__ == "__main__":
    unittest.main()
