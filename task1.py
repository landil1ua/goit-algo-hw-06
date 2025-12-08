import networkx as nx
import matplotlib.pyplot as plt

# Створення графа
G = nx.Graph()

# Додавання вершин (станцій метро Праги)
stations = [
    # Line A stations (Green)
    'Dejvická', 'Hradčanská', 'Malostranská', 'Staroměstská', 'Můstek_A',
    'Muzeum_A', 'Náměstí Míru', 'Jiřího z Poděbrad', 'Flora',
    # Line B stations (Yellow)
    'Zličín', 'Stodůlky', 'Luka', 'Lužiny', 'Hůrka', 'Nové Butovice',
    'Jinonice', 'Radlická', 'Smíchovské nádraží', 'Můstek_B', 'Florenc_B',
    # Line C stations (Red)
    'Letňany', 'Prosek', 'Střížkov', 'Ládví', 'Kobylisy',
    'Nádraží Holešovice', 'Florenc_C', 'Muzeum_C',
]

G.add_nodes_from(stations)

# Додавання ребер (зв'язків між станціями) з вагою (час у хвилинах)
# Лінія A (Green)
green_line = [
    ('Dejvická', 'Hradčanská', 2),
    ('Hradčanská', 'Malostranská', 2),
    ('Malostranská', 'Staroměstská', 2),
    ('Staroměstská', 'Můstek_A', 2),
    ('Můstek_A', 'Muzeum_A', 2),
    ('Muzeum_A', 'Náměstí Míru', 2),
    ('Náměstí Míru', 'Jiřího z Poděbrad', 2),
    ('Jiřího z Poděbrad', 'Flora', 2),
]

# Лінія B (Yellow)
yellow_line = [
    ('Zličín', 'Stodůlky', 3),
    ('Stodůlky', 'Luka', 2),
    ('Luka', 'Lužiny', 2),
    ('Lužiny', 'Hůrka', 2),
    ('Hůrka', 'Nové Butovice', 2),
    ('Nové Butovice', 'Jinonice', 3),
    ('Jinonice', 'Radlická', 2),
    ('Radlická', 'Smíchovské nádraží', 3),
    ('Smíchovské nádraží', 'Můstek_B', 2),
    ('Můstek_B', 'Florenc_B', 3),
]

# Лінія C (Red)
red_line = [
    ('Letňany', 'Prosek', 2),
    ('Prosek', 'Střížkov', 2),
    ('Střížkov', 'Ládví', 2),
    ('Ládví', 'Kobylisy', 3),
    ('Kobylisy', 'Nádraží Holešovice', 3),
    ('Nádraží Holešovice', 'Florenc_C', 3),
    ('Florenc_C', 'Muzeum_C', 2),
]

# Пересадочні вузли (Interchanges) - час пересадки 5 хвилин
interchanges = [
    ('Můstek_A', 'Můstek_B', 5),
    ('Muzeum_A', 'Muzeum_C', 5),
    ('Florenc_B', 'Florenc_C', 5),
]

G.add_weighted_edges_from(green_line)
G.add_weighted_edges_from(yellow_line)
G.add_weighted_edges_from(red_line)
G.add_weighted_edges_from(interchanges)

if __name__ == "__main__":
    # Визуалізація графа
    node_colors = []
    for node in G.nodes():
        if node in ['Dejvická', 'Hradčanská', 'Malostranská', 'Staroměstská',
                    'Můstek_A', 'Muzeum_A', 'Náměstí Míru',
                    'Jiřího z Poděbrad', 'Flora']:
            node_colors.append('green')
        elif node in ['Zličín', 'Stodůlky', 'Luka', 'Lužiny', 'Hůrka',
                      'Nové Butovice', 'Jinonice', 'Radlická',
                      'Smíchovské nádraží', 'Můstek_B', 'Florenc_B']:
            node_colors.append('yellow')
        elif node in ['Letňany', 'Prosek', 'Střížkov', 'Ládví', 'Kobylisy',
                      'Nádraží Holešovice', 'Florenc_C', 'Muzeum_C']:
            node_colors.append('red')
        else:
            node_colors.append('gray')

    plt.figure(figsize=(15, 10))
    pos = nx.kamada_kawai_layout(G)

    # Малювання вузлів
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=500)

    # Малювання ребер
    nx.draw_networkx_edges(G, pos, edge_color='gray')

    # Малювання міток
    nx.draw_networkx_labels(G, pos, font_size=8, font_weight="bold")

    # Малювання ваг ребер
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
    plt.title("Скорочена модель транспортної мережі (Пражський метрополітен)")
    plt.show()

    # Аналіз основних характеристик
    num_nodes = G.number_of_nodes()
    num_edges = G.number_of_edges()
    degrees = dict(G.degree())

    print(f"Кількість вершин (станцій): {num_nodes}")
    print(f"Кількість ребер (перегонів + пересадок): {num_edges}")
    print("\nСтупінь вершин (кількість зв'язків):")
    for node, degree in degrees.items():
        print(f"{node}: {degree}")

    # Середній ступінь вершини
    avg_degree = sum(degrees.values()) / num_nodes
    print(f"\nСередній ступінь вершини: {avg_degree:.2f}")
