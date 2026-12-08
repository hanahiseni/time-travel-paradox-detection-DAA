
from src.services.timeline_service import TimelineService

from src.algorithms.paradox_detection import detect_paradoxes
from src.algorithms.timeline_validation import validate_timeline
from src.algorithms.topological_sort import topological_sort
from src.algorithms.algorithm_comparison import compare_algorithms
from src.algorithms.alternative_timelines import generate_alternative_timelines
from src.algorithms.graph_condensation import build_condensation_graph
from src.algorithms.timeline_repair import (
    find_minimum_repair,
    build_graph
)


class AnalysisService:

    def __init__(self):
        self.timeline_service = TimelineService()

    def analyze_timeline(self, timeline):
        graph = self.timeline_service.build_graph(timeline)

        condensation_graph, component_map, components = (
            build_condensation_graph(graph)
        )

        validation = validate_timeline(timeline, graph)
        paradoxes = detect_paradoxes(timeline, graph)
        comparison = compare_algorithms(graph)

        alternative_metrics = {}

        alternatives = generate_alternative_timelines(
            timeline,
            max_alternatives=timeline.max_alternative_timelines,
            metrics=alternative_metrics
        )

        repair = find_minimum_repair(
            timeline,
            timeline.get_time_travel_operations()
        )

        repair_result = {
            "repair_found": repair["repair_found"],
            "total_cost": repair["total_cost"],
            "explored_timelines": repair["explored_timelines"],
            "pruned_states": repair.get("pruned_states", 0),
            "search_limit_reached": repair.get("search_limit_reached", False),
            "optimality_proven": repair.get("optimality_proven", False),
            "repair_operations": [],
            "repaired_timeline": None,
            "is_consistent": False
        }

        if repair["repair_found"]:
            repaired_timeline = repair["repaired_timeline"]
            repaired_graph = build_graph(repaired_timeline)

            repaired_validation = validate_timeline(
                repaired_timeline,
                repaired_graph
            )

            repaired_paradoxes = detect_paradoxes(
                repaired_timeline,
                repaired_graph
            )

            repair_result["is_consistent"] = (
                repaired_validation["is_valid"]
                and len(repaired_paradoxes) == 0
            )

            repair_result["repaired_timeline"] = {
                "timeline_name": repaired_timeline.name,
                "events": [
                    {
                        "id": event.id,
                        "name": event.name,
                        "timestamp": event.timestamp,
                        "is_time_travel": event.is_time_travel
                    }
                    for event in repaired_timeline.get_all_events()
                ]
            }

            repair_result["repair_operations"] = [
                {
                    "operation_id": operation.operation_id,
                    "operation_type": operation.operation_type,
                    "target_event_id": operation.target_event_id,
                    "cost": operation.cost
                }
                for operation in repair["repair_operations"]
            ]

        metrics = {
            "paradoxes_detected": len(paradoxes),
            "events_analyzed": timeline.get_event_count(),
            "candidate_timelines_explored": alternative_metrics.get(
                "explored_candidates", 0
            ),
            "minimum_repair_cost": repair_result["total_cost"]
        }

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
            "algorithm_comparison": comparison,
            "alternative_timelines": alternatives,
            "alternative_metrics": alternative_metrics,
            "repair": repair_result,
            "metrics": metrics,
            "strongly_connected_components": components,
            "component_map": component_map,
            "condensation_graph": {
                "nodes": condensation_graph.get_nodes(),
                "edges": [
                    [node, neighbor]
                    for node in condensation_graph.get_nodes()
                    for neighbor in condensation_graph.get_neighbors(node)
                ]
            }
        }
