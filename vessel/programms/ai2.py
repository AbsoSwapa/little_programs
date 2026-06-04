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

N = {
	'a': 3,
	'b': 2,
	'c': 1,
	# 'd': set('e'),
	# 'e': set('f'),
	# 'f': set('cgh'),
	# 'g': set('fh'),
	# 'h': set('fg')
}

# a, b, c, d, e, f, g, h = range(8)
# K = [
# 	[b, c, d, e, f], # a
# 	[c, e], # b
# 	[d], # c
# 	[e], # d
# 	[f], # e
# 	[c, g, h], # f
# 	[f, h], # g
# 	[f, g] # h
# ]

G = nx.Graph()
# G.add_nodes_from(N)
G.add_edge("a","b", weight=5)
G.add_edge("b","c", weight=10)
G.add_edge("a","c", weight=15)
# G.add_edges_from([("a","c")])
# G.add_edges_from([("a","d")])
# G.add_edges_from([("a","e")])
# G.add_edges_from([("a","f")])
# G.add_edges_from([("b","c")])
# G.add_edges_from([("b","e")])
# G.add_edges_from([("c","d")])
# G.add_edges_from([("d","e")])
# G.add_edges_from([("e","f")])
# G.add_edges_from([("f","c")])
# G.add_edges_from([("f","g")])
# G.add_edges_from([("f","h")])
# G.add_edges_from([("g","f")])
# G.add_edges_from([("g","h")])
# G.add_edges_from([("h","f")])
# G.add_edges_from([("h","g")])


def heuristic(u, v):
    return 0

try:
    path = nx.astar_path(G, 'a', 'c', heuristic = heuristic, weight = 'weight')
    print(f"Кратчайший путь: {path}")
except nx.NetworkXNoPath:
    print("Путь не найден")

print(BinaryTreeNode(N))
nx.draw(G, with_labels=True, node_color='lightblue')
plt.show()