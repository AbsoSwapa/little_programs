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

G = nx.Graph()

edges = [
    ("A", "B", 10),
    ("B", "C", 15),
    ("A", "D", 5),
    ("C", "D", 7),
]
G.add_weighted_edges_from(edges)

try:
    path = nx.shortest_path(G, source="A", target="C", weight="weight")
    path_cost = nx.shortest_path_length(G, source="A", target="C", weight="weight")
    print(f"Самый дешевый: {'->'.join(path)}")
    print(f"")
except nx.NetworkXNoPath:
    print("Пути между точками не существует")

print(BinaryTreeNode(edges))
nx.draw(G, with_labels=True, node_color='lightblue')
plt.show()