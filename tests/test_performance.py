
import time
import unittest

from src.utils.performance_metrics import PerformanceMetrics


class TestPerformanceMetrics(unittest.TestCase):

    def test_initial_values(self):
        metrics = PerformanceMetrics()

        self.assertIsNone(metrics.start_time)
        self.assertEqual(metrics.execution_time, 0)
        self.assertEqual(metrics.memory_usage, 0)

    def test_start(self):
        metrics = PerformanceMetrics()
        metrics.start()

        self.assertIsNotNone(metrics.start_time)

        metrics.stop()

    def test_stop_returns_all_metrics(self):
        metrics = PerformanceMetrics()
        metrics.start()

        result = metrics.stop()

        self.assertIn("execution_time", result)
        self.assertIn("memory_usage_kb", result)
        self.assertIn("current_memory_kb", result)
        self.assertIn("peak_memory_kb", result)

    def test_execution_time_is_non_negative(self):
        metrics = PerformanceMetrics()
        metrics.start()

        time.sleep(0.01)

        result = metrics.stop()

        self.assertGreaterEqual(result["execution_time"], 0)

    def test_memory_usage_is_non_negative(self):
        metrics = PerformanceMetrics()
        metrics.start()

        data = [i for i in range(1000)]

        result = metrics.stop()

        self.assertGreaterEqual(result["memory_usage_kb"], 0)
        self.assertGreaterEqual(result["peak_memory_kb"], 0)
        self.assertGreaterEqual(result["current_memory_kb"], 0)


if __name__ == "__main__":
    unittest.main()
