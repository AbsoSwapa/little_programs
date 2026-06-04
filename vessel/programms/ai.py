# # # import pillow
# # import pytesseract
# # from PIL import Image
# #
# # def open_file(image_name):
# #     image = Image.open(image_name)
# #     text = pytesseract.image_to_string(image)
# #     return text
# #
# # print(open_file("text.png"))
# #
# # def ocr_core(filename):
# #     text = pytesseract.image_to_string(image.open(filename))
# #     return text
# #
# # print(ocr_core("text.png"))
# #
# # from PIL import Image
# # import pytesseract
# #
# # img = Image.open("text.jpg")
# # roi = img.crop((50, 50, 300, 300))
# # img.show()
# # text = pytesseract.image_to_string(roi)
# # print(text)
#
# # import torch
# #
# # data = [[1, 2], [3, 4]]
# # my_tensor = torch.tensor(data)
# #
# # print(my_tensor)
#
# import numpy as np
#
# tensor_1d = np.array([1, 2, 3])
# tensor_2d = np.array([[1, 2], [3, 4]])
# tensor_3d = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
#
# print(tensor_1d)
# print(tensor_2d)
# print(tensor_3d)
#
# print(tensor_1d.shape)
# print(np.sum(tensor_2d))
# print(tensor_2d * 2)
#-------------------------------------
# spis = []
# user = 0
# while True:
#     user = input("Введите связанные числа без пробелов: ")
#     if user == "stop":
#         break
#     num = tuple(int(i) for i in user)
#     spis.append(num)
#
# print(spis)
#------------------------------------
# from collections import defaultdict, deque
#
# class Graph:
#     def __init__(self):
#         self.graph = defaultdict(list) # Список смежности
#
#     def add_edge(self, u, v, is_directed=False):
#         """Добавляет ребро между u и v."""
#         self.graph[u].append(v)
#         if not is_directed:
#             self.graph[v].append(u) # Для неориентированного
#
#     def bfs(self, start_node):
#         """Выполняет BFS графа, начиная с start_node."""
#         if start_node not in self.graph:
#             print(f"Стартовая вершина {start_node} отсутствует.")
#             return []
#
#         visited = {start_node} # Используем set для O(1) проверки
#         queue = deque([start_node])
#         result_order = [] # Список для хранения порядка обхода
#
#         while queue:
#             current_node = queue.popleft()
#             result_order.append(current_node) # Обрабатываем
#
#             for neighbor in self.graph[current_node]:
#                 if neighbor not in visited:
#                     visited.add(neighbor)
#                     queue.append(neighbor)
#         print(f"BFS от {start_node}: {result_order}")
#         return result_order
#
# # --- Создаем граф (ориентированный) ---
# # 0 -> 1, 0 -> 2
# # 1 -> 2
# # 2 -> 0, 2 -> 3
# # 3 -> 3
# g_bfs = Graph()
# g_bfs.add_edge(0, 1, is_directed=True)
# g_bfs.add_edge(0, 2, is_directed=True)
# g_bfs.add_edge(1, 2, is_directed=True)
# g_bfs.add_edge(2, 0, is_directed=True) # Цикл!
# g_bfs.add_edge(2, 3, is_directed=True)
# g_bfs.add_edge(3, 3, is_directed=True) # Петля!
#
# g_bfs.bfs(2)
#---------------------------------------------
# def dfs_recursive(graph, start, visited=None):
#     """
#     Рекурсивный поиск в глубину
#
#     Args:
#         graph: словарь со списками смежности
#         start: начальная вершина
#         visited: множество посещенных вершин
#     """
#     if visited is None:
#         visited = set()
#
#     visited.add(start)
#     print(start, end=' ')
#
#     for neighbor in graph[start]:
#         if neighbor not in visited:
#             dfs_recursive(graph, neighbor, visited)
#
#     return visited
#
# graph = {
#     'A': ['B', 'C'],
#     'B': ['A', 'D', 'E'],
#     'C': ['A', 'F'],
#     'D': ['B'],
#     'E': ['B', 'F'],
#     'F': ['C', 'E']
# }
#
# print("DFS (рекурсивный):")
# dfs_recursive(graph, 'A')
# print()
#
# print("DFS (итеративный):")
# dfs_recursive(graph, 'A')
# print()
#
# print("BFS:")
# # bfs(graph, 'A')
# print()
#----------------------------------------

from collections import defaultdict, deque

class Graph:
    def __init__(self):
        self.graph = defaultdict(list) # Список смежности

    def add_edge(self, u, v, is_directed=False):
        """Добавляет ребро между u и v."""
        self.graph[u].append(v)
        if not is_directed:
            self.graph[v].append(u) # Для неориентированного

    def bfs(self, start_node):
        """Выполняет BFS графа, начиная с start_node."""
        if start_node not in self.graph:
            print(f"Стартовая вершина {start_node} отсутствует.")
            return []

        visited = {start_node} # Используем set для O(1) проверки
        queue = deque([start_node])
        result_order = [] # Список для хранения порядка обхода

        while queue:
            current_node = queue.popleft()
            result_order.append(current_node) # Обрабатываем

            for neighbor in self.graph[current_node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        print(f"BFS от {start_node}: {result_order}")
        return result_order

# --- Создаем граф (ориентированный) ---
# 1 -> 2, 1 -> 10, 1 -> 8
# 2 -> 1, 2 -> 3, 2 -> 10
# 3 -> 2, 3 -> 4, 3 -> 9
# 4 -> 3, 4 -> 5
# 5 -> 4, 5 -> 10, 5 -> 6
# 6 -> 5, 6 -> 7, 6 -> 9
# 7 -> 6, 7 -> 9, 7 -> 8
# 8 -> 7, 8 -> 9, 8 -> 1, 8 -> 10
# 9 -> 6, 9 -> 8, 9 -> 7, 9 -> 3
# 10 -> 1, 10 -> 5, 10 -> 2, 10 -> 8
g_bfs = Graph()
g_bfs.add_edge(1, 2, is_directed=True)
g_bfs.add_edge(1, 10, is_directed=True)
g_bfs.add_edge(1, 8, is_directed=True)
g_bfs.add_edge(2, 1, is_directed=True)
g_bfs.add_edge(2, 3, is_directed=True)
g_bfs.add_edge(2, 10, is_directed=True)
g_bfs.add_edge(3, 2, is_directed=True)
g_bfs.add_edge(3, 4, is_directed=True)
g_bfs.add_edge(3, 9, is_directed=True)
g_bfs.add_edge(4, 3, is_directed=True)
g_bfs.add_edge(4, 5, is_directed=True)
g_bfs.add_edge(5, 4, is_directed=True)
g_bfs.add_edge(5, 10, is_directed=True)
g_bfs.add_edge(5, 6, is_directed=True)
g_bfs.add_edge(6, 5, is_directed=True)
g_bfs.add_edge(6, 7, is_directed=True)
g_bfs.add_edge(6, 9, is_directed=True)
g_bfs.add_edge(7, 6, is_directed=True)
g_bfs.add_edge(7, 9, is_directed=True)
g_bfs.add_edge(7, 8, is_directed=True)
g_bfs.add_edge(8, 7, is_directed=True)
g_bfs.add_edge(8, 9, is_directed=True)
g_bfs.add_edge(8, 1, is_directed=True)
g_bfs.add_edge(8, 10, is_directed=True)
g_bfs.add_edge(9, 6, is_directed=True)
g_bfs.add_edge(9, 8, is_directed=True)
g_bfs.add_edge(9, 7, is_directed=True)
g_bfs.add_edge(9, 3, is_directed=True)
g_bfs.add_edge(10, 1, is_directed=True)
g_bfs.add_edge(10, 5, is_directed=True)
g_bfs.add_edge(10, 2, is_directed=True)
g_bfs.add_edge(10, 8, is_directed=True)


g_bfs.bfs(2)
# Ожидаемый вывод: BFS от 2: [2, 0, 3, 1]
