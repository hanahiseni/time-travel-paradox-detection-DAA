from src.services.timeline_service import TimelineService

from src.algorithms.paradox_detection import detect_paradoxes
from src.algorithms.timeline_validation import validate_timeline
from src.algorithms.topological_sort import topological_sort
from src.algorithms.algorithm_comparison import compare_algorithms


class AnalysisService:

    def __init__(self):
        self.timeline_service = TimelineService()

    def analyze_timeline(self, timeline):
        graph = self.timeline_service.build_graph(timeline)

        validation = validate_timeline(timeline, graph)

        paradoxes = detect_paradoxes(timeline, graph)

        comparison = compare_algorithms(graph)

        return {
            "timeline_summary": self.timeline_service.get_timeline_summary(
                timeline
            ),
            "is_consistent": (
                validation["is_valid"] and len(paradoxes) == 0
            ),
            "validation": validation,
            "paradoxes": paradoxes,
            "topological_order": topological_sort(graph),
            "algorithm_comparison": comparison
        }