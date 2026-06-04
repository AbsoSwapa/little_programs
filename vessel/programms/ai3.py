import heapq
import networkx as nx
import matplotlib.pyplot as plt

class BinaryTreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None



    def insert(root, value):
        if root is None:
            return BinaryTreeNode(value)
        if value < root.value:
            root.left = insert(root.left, value)
        else:
            root.right = insert(root.right, value)
            return root

    def search(root, value):
        if root is None or root.value == value:
            return root
        if value < root.value:
            return search(root.left, value)
            return search(root.right, value)

    def min_value_node(node):
        current = node
        while current.left is not None:
            current = current.left
            return current

    def delete(root, value):
        if root is None:
            return root

        if value < root.value:
            root.left = delete(root.left, value)
        elif value > root.value:
            root.right = delete(root.right, value)
        else:
        # Узел с одним потомком или без потомков
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left

    # Узел с двумя потомками
        root.value = min_value_node(root.right).value
        root.right = delete(root.right, root.value)

        return root

def find_cheapest_path(graph, start, end):
    queue = [(0, start, [start])]
    visited = set()

    while queue:
        (cost, current_node, path) = heapq.heappop(queue)

        if current_node in visited:
            continue

        visited.add(current_node)

        if current_node == end:
            return cost, path

        for neighbor, weight in graph.get(current_node, {}).items():
            if neighbor not in visited:
                heapq.heappush(queue, (cost + weight, neighbor, path + [neighbor]))

    return float('inf'), []

G = nx.Graph()

# edges = [
#     ("A", "B", 10),
#     ("B", "C", 15),
#     ("A", "D", 5),
#     ("C", "D", 7),
# ]

# graph = [
#     ("A", "B", 10),
#     ("A", "C", 50),
#     ("A", "D", 5),
#     ("B", "C", 20),
#     ("B", "D", 15),
#     ("D", "B", 2),
#     ("C", "D", 10),
#     ("C", "C", 0)
# ]

graph = {'A': {'B': 10, 'C': 50, 'D': 5},
         'B': {'C': 20, 'D': 15},
         'D': {'B': 2, 'C': 10},
         'C': {}}

G.add_weighted_edges_from(graph)

total_cost, full_path = find_cheapest_path(graph, 'A', 'C')
print(f"Самый дешевый: {full_path}")
print(f"Общая стоимость: {total_cost}")

print(BinaryTreeNode(graph))
nx.draw(G, with_labels=True, node_color='lightblue')
plt.show()