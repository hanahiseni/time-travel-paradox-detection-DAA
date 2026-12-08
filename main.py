import json

from src.models.event import Event
from src.models.timeline_model import TimelineModel
from src.models.time_travel_operation import TimeTravelOperation
from src.services.analysis_service import AnalysisService
from src.utils.performance_metrics import PerformanceMetrics


def load_timeline(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    timeline = TimelineModel(
    data["name"],
    max_alternative_timelines=data.get("max_alternative_timelines", 5)
)

    for event_data in data["events"]:
        event = Event(
            id=event_data["id"],
            name=event_data["name"],
            timestamp=event_data["timestamp"],
            location=event_data.get("location", ""),
            affected_entities=event_data.get("affected_entities", []),
            dependencies=event_data.get("dependencies", []),
            consequences=event_data.get("consequences", []),
            modification_cost=event_data.get("modification_cost", 1),
            is_time_travel=event_data.get("is_time_travel", False),
            destination_time=event_data.get("destination_time"),
            target_event_id=event_data.get("target_event_id"),
            contradicts_event_id=event_data.get("contradicts_event_id")
        )

        timeline.add_event(event)

    for operation_data in data.get("time_travel_operations", []):
        operation = TimeTravelOperation(
            operation_id=operation_data["operation_id"],
            operation_type=operation_data["operation_type"],
            target_event_id=operation_data["target_event_id"],
            cost=operation_data["cost"],
            new_timestamp=operation_data.get("new_timestamp"),
            modifications=operation_data.get("modifications")
        )

        timeline.add_time_travel_operation(operation)

    return timeline


def main():
    timeline_files = [
        "data/input/small_timeline.json",
        "data/input/medium_timeline.json",
        "data/input/large_timeline.json"
    ]

    analysis_service = AnalysisService()

    for file_path in timeline_files:
        timeline = load_timeline(file_path)

        metrics = PerformanceMetrics()
        metrics.start()

        results = analysis_service.analyze_timeline(timeline)

        performance = metrics.stop()

        results["performance"] = performance

        print("\n" + "=" * 70)
        print(f"ANALYSIS: {timeline.name}")
        print("=" * 70)

        print(
            json.dumps(
                results,
                indent=4,
                ensure_ascii=False,
                default=str
            )
        )


if __name__ == "__main__":
    main()


