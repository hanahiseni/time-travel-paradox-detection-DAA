
class Graph:

    def __init__(self):
        self.adjacency_list = {}

    def add_node(self, node):
        if node not in self.adjacency_list:
            self.adjacency_list[node] = set()

    def add_edge(self, source, destination):
        self.add_node(source)
        self.add_node(destination)
        self.adjacency_list[source].add(destination)

    def remove_edge(self, source, destination):
        if source in self.adjacency_list:
            self.adjacency_list[source].discard(destination)

    def remove_node(self, node):
        if node not in self.adjacency_list:
            return False

        del self.adjacency_list[node]

        for neighbors in self.adjacency_list.values():
            neighbors.discard(node)

        return True

    def get_neighbors(self, node):
        return self.adjacency_list.get(node, set()).copy()

    def get_nodes(self):
        return list(self.adjacency_list.keys())

    def has_edge(self, source, destination):
        return (
            source in self.adjacency_list
            and destination in self.adjacency_list[source]
        )

    def has_node(self, node):
        return node in self.adjacency_list

    def get_node_count(self):
        return len(self.adjacency_list)

    def get_edge_count(self):
        return sum(len(neighbors) for neighbors in self.adjacency_list.values())

    def copy(self):
        new_graph = Graph()

        for node in self.get_nodes():
            new_graph.add_node(node)

        for source in self.get_nodes():
            for destination in self.get_neighbors(source):
                new_graph.add_edge(source, destination)

        return new_graph
