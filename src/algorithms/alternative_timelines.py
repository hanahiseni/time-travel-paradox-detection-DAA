from src.algorithms.graph import Graph
from src.algorithms.cycle_detection import detect_cycle
from src.algorithms.topological_sort import topological_sort


def generate_alternative_timelines(timeline, max_alternatives):
    alternatives = []
    events = timeline.get_all_events()

    if max_alternatives <= 0:
        return alternatives

    def explore(index, selected_events):
        if len(alternatives) >= max_alternatives:
            return

        if index == len(events):
            graph = Graph()
            selected_ids = {
                event.id for event in selected_events
            }

            for event in selected_events:
                graph.add_node(event.id)

            valid = True

            for event in selected_events:
                for dependency in event.dependencies:
                    if dependency not in selected_ids:
                        valid = False
                        break

                    graph.add_edge(dependency, event.id)

                if not valid:
                    break

            if valid and not detect_cycle(graph):
                alternatives.append({
                    "events": [
                        event.id for event in selected_events
                    ],
                    "order": topological_sort(graph)
                })

            return

        current_event = events[index]

        explore(
            index + 1,
            selected_events + [current_event]
        )

        explore(index + 1, selected_events)

    explore(0, [])

    return alternatives