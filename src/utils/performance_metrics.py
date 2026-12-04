import time
import tracemalloc


class PerformanceMetrics:

    def __init__(self):
        self.start_time = None
        self.execution_time = 0
        self.memory_usage = 0

    def start(self):
        tracemalloc.start()
        self.start_time = time.perf_counter()

    def stop(self):
        self.execution_time = time.perf_counter() - self.start_time

        current_memory, peak_memory = tracemalloc.get_traced_memory()

        self.memory_usage = peak_memory / 1024

        tracemalloc.stop()

        return {
            "execution_time": self.execution_time,
            "memory_usage_kb": self.memory_usage,
            "current_memory_kb": current_memory / 1024,
            "peak_memory_kb": peak_memory / 1024
        }