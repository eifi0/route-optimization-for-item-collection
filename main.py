from matplotlib.animation import FuncAnimation
import networkx as nx
import matplotlib.pyplot as plt
from ant import *

ITERATIONS = 50
NUMBER_OF_ANTS = 50

# generate a random graph with item labels
global graph
graph = Graph()
pos = nx.spring_layout(graph.graph, seed=1)

def update(index):
    """define what is shown on the screen"""
    ax.clear()

    ants = graph.run_ants(NUMBER_OF_ANTS) # let ants run on the graph
    sorted_ants = sorted(
        ants, key=lambda ant: ant.score  # sort ants according to score
    )
    graph.update(
        sorted_ants[0:5]  # pick the first best ants to update graph probabilities
    )

    trail_values = [round(graph.trails[a][b], 2) for (a, b) in graph.graph.edges()]
    edge_labels = {(u, v): d["weight"] for u, v, d in graph.graph.edges(data=True)}

    nx.draw(graph.graph, pos=pos)
    nx.draw_networkx_nodes(
        graph.graph, pos=pos, nodelist=[0], node_color="tab:green" # color start node in green
    )  
    nx.draw_networkx_labels(graph.graph, pos, graph.labels, font_size=10)

    nx.draw_networkx_edges(
        graph.graph, pos, width=[l * 110 for l in trail_values], edge_color="tab:orange" # set edge width according to trail value
    )
    nx.draw_networkx_edge_labels(graph.graph, pos, edge_labels)
    ax.set_title("Generation " + str(index))


fig, ax = plt.subplots()
ax.axis("off")

animation = FuncAnimation(
    fig, update, interval=10, frames=ITERATIONS, repeat=False
)
plt.show()
