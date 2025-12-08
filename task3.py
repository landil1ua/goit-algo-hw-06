import networkx as nx

from task1 import G


def dijkstra(graph, start):
    # Ініціалізація відстаней та множини невідвіданих вершин
    distances = {vertex: float('infinity') for vertex in graph.nodes}
    distances[start] = 0
    unvisited = list(graph.nodes)

    # Словник для відновлення шляху
    previous_nodes = {vertex: None for vertex in graph.nodes}

    while unvisited:
        # Знаходження вершини з найменшою відстанню серед невідвіданих
        current_vertex = min(unvisited, key=lambda vertex: distances[vertex])

        # Якщо поточна відстань є нескінченністю, то ми завершили роботу
        if distances[current_vertex] == float('infinity'):
            break

        for neighbor in graph[current_vertex]:
            # Отримуємо вагу ребра. Якщо вага не задана, вважаємо її рівною 1
            weight = graph[current_vertex][neighbor].get('weight', 1)
            distance = distances[current_vertex] + weight

            # Якщо нова відстань коротша, то оновлюємо найкоротший шлях
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_nodes[neighbor] = current_vertex

        # Видаляємо поточну вершину з множини невідвіданих
        unvisited.remove(current_vertex)

    return distances, previous_nodes


def reconstruct_path(previous_nodes, start, end):
    # Відновлюємо шлях від кінцевої вершини до початкової
    path = []
    current = end
    while current is not None:
        path.append(current)
        if current == start:
            break
        current = previous_nodes[current]

    # Якщо шлях не знайдено
    if not path or path[-1] != start:
        return []
    return path[::-1]


# Знаходження найкоротших шляхів для всіх вершин
start_node = "Zličín"
print(f"--- Алгоритм Дейкстри: Найкоротші шляхи від станції {start_node} ---")

distances, previous_nodes = dijkstra(G, start_node)

# Вивід результатів для всіх інших станцій
for target_node in G.nodes:
    if start_node != target_node:
        path = reconstruct_path(previous_nodes, start_node, target_node)
        print(f"До {target_node}: {distances[target_node]} хв, шлях: {path}")

# Перевірка конкретного маршруту з Завдання 2
end_node = "Letňany"
path_to_end = reconstruct_path(previous_nodes, start_node, end_node)

if path_to_end:
    print(f"\nНайкоротший шлях від {start_node} до {end_node}: "
          f"{path_to_end}, час: {distances[end_node]} хв")
else:
    print(f"\nШлях від {start_node} до {end_node} не знайдено")

# Порівняння з вбудованою функцією NetworkX
print("\n--- Перевірка NetworkX ---")
nx_length = nx.dijkstra_path_length(G, start_node, end_node, weight='weight')
nx_path = nx.dijkstra_path(G, start_node, end_node, weight='weight')
print(f"NetworkX довжина шляху: {nx_length} хв")
print(f"NetworkX шлях: {nx_path}")
