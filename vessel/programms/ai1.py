class TreeNode:
    """Представляет узел бинарного дерева."""
    def __init__(self, key):
        self.key = key     # Данные узла
        self.left = None   # Ссылка на левого потомка
        self.right = None  # Ссылка на правого потомка

    def __repr__(self):
        """Строковое представление узла (показывает ключ)."""
        return f"Node({self.key})"

# 1. Узлы-листья (операнды)
node1, node2, node3 = TreeNode(1), TreeNode(2), TreeNode(3)
# 2. Узлы-операторы
node_plus, node_multiply = TreeNode('+'), TreeNode('*')

# 3. Строим связи
node_plus.left, node_plus.right = node1, node2
node_multiply.left, node_multiply.right = node_plus, node3

# 4. Корень дерева
root_expression_tree = node_multiply
print(f"Корень дерева: {root_expression_tree}")

def inorder(node):
    """In-order (LNR) обход."""
    return inorder(node.left) + [node.key] + inorder(node.right) if node else []

def preorder(node):
    """Pre-order (NLR) обход."""
    return [node.key] + preorder(node.left) + preorder(node.right) if node else []

def postorder(node):
    """Post-order (LRN) обход."""
    return postorder(node.left) + postorder(node.right) + [node.key] if node else []

root = TreeNode('F')
root.left = TreeNode('B'); root.right = TreeNode('G')
root.left.left = TreeNode('A'); root.left.right = TreeNode('D')
root.left.right.left = TreeNode('C'); root.left.right.right = TreeNode('E')
root.right.right = TreeNode('I'); root.right.right.left = TreeNode('H')

print(f"In-order   (LNR): {inorder(root)}")
print(f"Pre-order  (NLR): {preorder(root)}")
print(f"Post-order (LRN): {postorder(root)}")