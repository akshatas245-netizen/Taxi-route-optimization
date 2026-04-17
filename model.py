import networkx as nx
import random


def build_graph(df):
    G = nx.Graph()

    src_col = df.columns[0]
    dst_col = df.columns[1]
    weight_col = df.columns[2] if len(df.columns) >= 3 else None

    for _, row in df.iterrows():
        try:
            weight = float(row[weight_col]) if weight_col else 1
        except:
            weight = 1
        G.add_edge(str(row[src_col]), str(row[dst_col]), weight=weight)

    return G


def train_q_learning(G, source, destination, episodes=800):
    q_table = {
        node: {nbr: 0 for nbr in G.neighbors(node)}
        for node in G.nodes()
    }

    alpha = 0.1
    gamma = 0.9
    epsilon = 0.3

    for _ in range(episodes):
        current = source
        visited = set()

        for _ in range(50):
            if current == destination:
                break

            neighbors = list(G.neighbors(current))
            if not neighbors:
                break

            valid_neighbors = [n for n in neighbors if n not in visited]
            if not valid_neighbors:
                break

            if random.random() < epsilon:
                next_node = random.choice(valid_neighbors)
            else:
                next_node = max(
                    valid_neighbors,
                    key=lambda n: q_table[current].get(n, 0)
                )

            weight = G[current][next_node]['weight']
            reward = -weight
            if next_node == destination:
                reward = 100

            max_future = max(q_table[next_node].values()) if q_table[next_node] else 0

            q_table[current][next_node] += alpha * (
                reward + gamma * max_future - q_table[current][next_node]
            )

            visited.add(current)
            current = next_node

    return q_table


def get_rl_path(G, q_table, source, destination):
    path = [source]
    current = source
    visited = {source}

    for _ in range(len(G.nodes()) * 2):
        if current == destination:
            return path

        if current not in q_table or not q_table[current]:
            return []

        candidates = [n for n in q_table[current].keys() if n not in visited]
        if not candidates:
            return []

        next_node = max(candidates, key=lambda n: q_table[current].get(n, 0))

        path.append(next_node)
        visited.add(next_node)
        current = next_node

    return []


def get_random_route(df, source, destination):
    G = build_graph(df)
    q_table = train_q_learning(G, source, destination)
    return get_rl_path(G, q_table, source, destination)


def get_shortest_path(df, source, destination):
    G = build_graph(df)
    try:
        return nx.shortest_path(G, source=source, target=destination, weight='weight')
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return []