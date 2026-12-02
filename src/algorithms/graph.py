
class Graph:

    def __init__(self):
        self.adjacency_list = {}

    def add_node(self, node):
        if node not in self.adjacency_list:
            self.adjacency_list[node] = []

    def add_edge(self, source, destination):
        self.add_node(source)
        self.add_node(destination)

        if destination not in self.adjacency_list[source]:
            self.adjacency_list[source].append(destination)

    def get_neighbors(self, node):
        return self.adjacency_list.get(node, [])

    def get_nodes(self):
        return list(self.adjacency_list.keys())

    def get_edge_count(self):
        count = 0

        for neighbors in self.adjacency_list.values():
            count += len(neighbors)

        return count
