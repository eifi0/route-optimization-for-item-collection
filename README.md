# Route optimization for item collection

This repository is a personal project aiming at exploring a metaheuristic optimization method.

## The problem 
You are in a graph and you want to eat a sandwich. Each vertex of the graph can give you one ingredient. For example, you want to collect "bread", "cheese" and "salad". You want to find the shortest path that brings you all the needed ingredients for your sandwich.

**Input** : Weighted graph G with item labels for each vertex. \
**Output**: Shortest path in G that collects at least one of every item.

## Resolution Method
I used a metaheuristic algorithm to solve this problem: Ant colony optimization (concept introduced by Dorigo, 1992)

This algorithm imitates the behavior of ants. At each iteration, let several ants go randomly through the graph and find a solution for the problem described above. Good solutions (shortest paths) leave a trail of greater probabilities for these edges to be taken by future ants. 
The trails also evaporate a little bit over time to leave the possibility to explore new paths.

## Visualization
I implemented a visualization of the algorithm's iterations using Matplolib. 

As you can see in the pictures below, the solution stands out after more iterations.

![alt text](image-3.png)
![alt text](image-6.png)

## Requirements
A **Python** installation is required. \
You might want to set up a virtual environment before installing the libraries. \
You will need the libraries **NetworkX** and **Matplolib**.

Documentation : 
- Python : https://www.python.org/
- NetworkX : https://networkx.org/en/
- Matplotlib : https://matplotlib.org/ 
