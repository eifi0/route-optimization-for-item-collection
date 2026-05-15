import networkx as nx
import random

ITEMS = ["B", "C", "S", "E", "J", "L", "P"]
EVAPORATION_FACTOR = 0.7

class Ant:
    def __init__(self):
        self.score = 0
        self.path = []

    def set_score(self):
        """calculates score of the ant, defining how good the ant's solution is"""
        self.score = sum([weight for (_, weight) in self.path])


class Graph:
    def __init__(self):
        """initialize a random graph with weights and labels, an adjacency list for better computation and a trail matrix"""
        self.graph = nx.fast_gnp_random_graph(10, 0.5)

        for edge in self.graph.edges():
            self.graph.add_edge(edge[0], edge[1], weight=0.1)

        random_labels = ITEMS + [
            random.choice(ITEMS)  # ensuring there is at least one of each label
            for _ in range(0, self.graph.number_of_nodes() - len(ITEMS))
        ]
        random.shuffle(random_labels)
        self.labels = dict(zip(self.graph.nodes(), random_labels))

        self.trails = [
            [0 for _ in range(len(self.graph.nodes))]
            for _ in range(len(self.graph.edges))
        ]  # starting with empty trails

        self.adjacencies = dict.fromkeys(self.graph.nodes(), [])
        for v1, v2 in self.graph.edges():
            random_weight = random.choice(range(1, 20))  # choosing random edge weight

            self.graph.add_edge(v1, v2, weight=random_weight)  # update in graph
            self.adjacencies.update(
                {
                    v1: (self.adjacencies[v1] + [(v2, random_weight)]),
                    v2: (self.adjacencies[v2] + [(v1, random_weight)]),
                }
            )
            self.trails[v1][v2] = 0.01  # starting with equal small values
            self.trails[v2][v1] = 0.01

    def run_ants(self, n: int):
        """lets n ants run randomly through the graph, the probability of taking an edge is greater if the trail has a high value"""
        ants = [Ant() for _ in range(0, n)]  # generate ants

        for ant in ants:
            remaining_labels = ITEMS
            current_node = 0
            ant.path.append((0, 0))
            remaining_labels = [
                l for l in remaining_labels if l != self.labels[current_node]
            ]
            while len(remaining_labels) > 0:
                neighbors = self.adjacencies[current_node]
                chosen_neighbor = random.choices(
                    neighbors,
                    [self.trails[current_node][n] for (n, _) in neighbors],
                    k=1,
                )[0]
                ant.path.append(chosen_neighbor)
                remaining_labels = [
                    l for l in remaining_labels if l != self.labels[chosen_neighbor[0]]
                ]
                current_node = chosen_neighbor[0]
            ant.set_score()
        return ants

    def update(self, ants: list[Ant]):
        """updates the ant trails : the existing trails evaporate a little bit and they are updated with the trails of the given ants"""

        # evaporation of all trails
        self.trails = [
            [t * (1 - EVAPORATION_FACTOR) for t in t_list] for t_list in self.trails
        ]

        for ant in ants:
            for i in range(0, len(ant.path) - 1):
                new_trail_value = 5 / ant.score 

                self.trails[ant.path[i][0]][ant.path[i + 1][0]] = new_trail_value
                self.trails[ant.path[i + 1][0]][ant.path[i][0]] = new_trail_value
        return

    def get_best_path(self):
        # TODO calculate best path
        return
