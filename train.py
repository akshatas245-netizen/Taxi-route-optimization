import networkx as nx
import random


def build_graph(df):
    G = nx.Graph()

    for _, row in df.iterrows():
        src = row['source']
        dst = row['destination']
        wt = row['distance']

        G.add_edge(src, dst, weight=wt)

    return G


# ✅ OPTIMAL ROUTE (DIJKSTRA)
def get_optimal_route(df, start, end):
    G = build_graph(df)

    try:
        path = nx.shortest_path(G, source=start, target=end, weight='weight')
        return path
    except:
        return []


# ✅ RL ROUTE (SIMULATED)
def get_rl_route(df, start, end, max_steps=50):
    G = build_graph(df)

    if start not in G or end not in G:
        return []

    current = start
    route = [current]
    visited = set()

    for _ in range(max_steps):
        if current == end:
            return route

        neighbors = list(G.neighbors(current))

        if not neighbors:
            break

        # pick least weight neighbor randomly (semi-intelligent)
        neighbors.sort(key=lambda x: G[current][x]['weight'])
        next_node = random.choice(neighbors[:min(3, len(neighbors))])

        if next_node in visited:
            break

        route.append(next_node)
        visited.add(current)
        current = next_node

    return route