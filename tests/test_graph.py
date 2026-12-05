
import unittest

from src.algorithms.graph import Graph


class TestGraph(unittest.TestCase):

    def setUp(self):
        self.graph = Graph()

    def test_empty_graph(self):
        self.assertEqual(self.graph.get_node_count(), 0)
        self.assertEqual(self.graph.get_edge_count(), 0)
        self.assertEqual(self.graph.get_nodes(), [])

    def test_add_node(self):
        self.graph.add_node("A")

        self.assertTrue(self.graph.has_node("A"))
        self.assertEqual(self.graph.get_node_count(), 1)

    def test_add_duplicate_node(self):
        self.graph.add_node("A")
        self.graph.add_node("A")

        self.assertEqual(self.graph.get_node_count(), 1)

    def test_add_edge(self):
        self.graph.add_edge("A", "B")

        self.assertTrue(self.graph.has_edge("A", "B"))
        self.assertEqual(self.graph.get_node_count(), 2)
        self.assertEqual(self.graph.get_edge_count(), 1)

    def test_add_duplicate_edge(self):
        self.graph.add_edge("A", "B")
        self.graph.add_edge("A", "B")

        self.assertEqual(self.graph.get_edge_count(), 1)

    def test_get_neighbors(self):
        self.graph.add_edge("A", "B")
        self.graph.add_edge("A", "C")

        self.assertEqual(
            self.graph.get_neighbors("A"),
            {"B", "C"}
        )

    def test_get_neighbors_for_missing_node(self):
        self.assertEqual(self.graph.get_neighbors("X"), set())

    def test_remove_edge(self):
        self.graph.add_edge("A", "B")
        self.graph.remove_edge("A", "B")

        self.assertFalse(self.graph.has_edge("A", "B"))
        self.assertEqual(self.graph.get_edge_count(), 0)

    def test_remove_nonexistent_edge(self):
        self.graph.add_node("A")

        self.graph.remove_edge("A", "B")

        self.assertEqual(self.graph.get_node_count(), 1)

    def test_remove_node(self):
        self.graph.add_edge("A", "B")
        self.graph.add_edge("B", "C")

        result = self.graph.remove_node("B")

        self.assertTrue(result)
        self.assertFalse(self.graph.has_node("B"))
        self.assertFalse(self.graph.has_edge("A", "B"))
        self.assertEqual(self.graph.get_node_count(), 2)
        self.assertEqual(self.graph.get_edge_count(), 0)

    def test_remove_nonexistent_node(self):
        result = self.graph.remove_node("X")

        self.assertFalse(result)

    def test_has_node_and_has_edge(self):
        self.graph.add_edge("A", "B")

        self.assertTrue(self.graph.has_node("A"))
        self.assertTrue(self.graph.has_node("B"))
        self.assertTrue(self.graph.has_edge("A", "B"))
        self.assertFalse(self.graph.has_edge("B", "A"))
        self.assertFalse(self.graph.has_node("C"))

    def test_self_loop(self):
        self.graph.add_edge("A", "A")

        self.assertTrue(self.graph.has_edge("A", "A"))
        self.assertEqual(self.graph.get_edge_count(), 1)

    def test_get_neighbors_returns_copy(self):
        self.graph.add_edge("A", "B")

        neighbors = self.graph.get_neighbors("A")
        neighbors.add("C")

        self.assertFalse(self.graph.has_edge("A", "C"))

    def test_copy_graph(self):
        self.graph.add_edge("A", "B")
        self.graph.add_edge("B", "C")

        copied_graph = self.graph.copy()

        self.assertEqual(
            copied_graph.get_node_count(),
            self.graph.get_node_count()
        )

        self.assertEqual(
            copied_graph.get_edge_count(),
            self.graph.get_edge_count()
        )

        self.assertTrue(copied_graph.has_edge("A", "B"))
        self.assertTrue(copied_graph.has_edge("B", "C"))

    def test_copy_is_independent(self):
        self.graph.add_edge("A", "B")

        copied_graph = self.graph.copy()
        copied_graph.add_edge("B", "C")

        self.assertFalse(self.graph.has_node("C"))
        self.assertTrue(copied_graph.has_node("C"))


if __name__ == "__main__":
    unittest.main()
