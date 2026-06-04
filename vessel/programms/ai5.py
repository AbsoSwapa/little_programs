import networkx as nx
import matplotlib.pyplot as plt

class seller:
    def __init__(self,name,adres, work):
        self.name=name
        self.adres=adres
        self.work=work

class product:
    def __init__(self,name,price,how_much):
        self.name=name
        self.price=price
        self.how_much=how_much

class shop:
    def __init__(self,name,adres,close):
        self.name=name
        self.adres=adres
        self.close=close

sellers = {"Seller1":seller("Игорь", "Новослободская 1", "Уборщик"),
           "Seller2":seller("Вадим", "Менделеевская 2", "Касир")}
products = {"Яблоки":[product("Зеленые", 10, 200),
                      product("Красные", 5, 50)],
            "Арбузы":[product("Круглые", 200, 40),
                      product("Овальные", 30, 20)]}
only_shop = [shop("Пятерочка", "Московская 3", False), shop("Дикси", "Московская 4", True)]

# class BinaryTreeNode:
#     def __init__(self, value):
#         self.value = value
#         self.left = None
#         self.right = None
#
#     def insert(root, value):
#         if root is None:
#             return BinaryTreeNode(value)
#         if value < root.value:
#             root.left = insert(root.left, value)
#         else:
#             root.right = insert(root.right, value)
#             return root
#
#     def search(root, value):
#         if root is None or root.value == value:
#             return root
#         if value < root.value:
#             return search(root.left, value)
#             return search(root.right, value)
#
#     def min_value_node(node):
#         current = node
#         while current.left is not None:
#             current = current.left
#             return current
#
#     def delete(root, value):
#         if root is None:
#             return root
#
#         if value < root.value:
#             root.left = delete(root.left, value)
#         elif value > root.value:
#             root.right = delete(root.right, value)
#         else:
#         # Узел с одним потомком или без потомков
#             if root.left is None:
#                 return root.right
#             elif root.right is None:
#                 return root.left
#
#     # Узел с двумя потомками
#         root.value = min_value_node(root.right).value
#         root.right = delete(root.right, root.value)
#
#         return root

graph = [
    [str(sellers["Seller1"]), str(only_shop[1]), str(products["Яблоки"][1]), str(products["Арбузы"][1])],
    [str(sellers["Seller2"]), str(only_shop[0]), str(products["Яблоки"][1]), str(products["Арбузы"][1])]]

print(graph[0][2])