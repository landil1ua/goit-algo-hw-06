from collections import deque
from task1 import G


def dfs_path(graph, start, goal):
    # Використовуємо стек для зберігання вершин та шляхів
    stack = [(start, [start])]
    # Множина відвіданих вершин
    visited = set()
    while stack:
        # Вилучаємо вершину та шлях зі стеку
        (vertex, path) = stack.pop()
        if vertex not in visited:
            # Якщо знайшли цільову вершину, повертаємо шлях
            if vertex == goal:
                return path
            # Додаємо вершину до відвіданих
            visited.add(vertex)
            # Додаємо всіх сусідів до стеку
            for neighbor in graph[vertex]:
                stack.append((neighbor, path + [neighbor]))
    return None


def bfs_path(graph, start, goal):
    # Використовуємо чергу для зберігання вершин та шляхів
    queue = deque([(start, [start])])
    # Множина відвіданих вершин
    visited = set()
    while queue:
        # Вилучаємо вершину та шлях з черги
        (vertex, path) = queue.popleft()
        if vertex not in visited:
            # Якщо знайшли цільову вершину, повертаємо шлях
            if vertex == goal:
                return path
            # Додаємо вершину до відвіданих
            visited.add(vertex)
            # Додаємо всіх сусідів до черги
            for neighbor in graph[vertex]:
                queue.append((neighbor, path + [neighbor]))
    return None


# Вибір вершин для пошуку шляху
start_node = "Zličín"
end_node = "Letňany"

# Пошук шляхів
dfs_result = dfs_path(G, start_node, end_node)
bfs_result = bfs_path(G, start_node, end_node)

print(f"Шлях від {start_node} до {end_node}:")
print(f"DFS: {dfs_result}")
print(f"BFS: {bfs_result}")

# Порівняння
if dfs_result and bfs_result:
    print("\nПорівняння результатів:")
    print(f"Довжина шляху DFS: {len(dfs_result) - 1} кроків")
    print(f"Довжина шляху BFS: {len(bfs_result) - 1} кроків")

print("\nВисновки:")
print("BFS (Breadth-First Search) знаходить найкоротший шлях у "
      "незваженому графі, оскільки він досліджує вершини рівень за рівнем.")
print("DFS (Depth-First Search) йде вглиб графа, тому знайдений шлях "
      "може бути не найкоротшим і залежить від порядку обходу сусідів.")
