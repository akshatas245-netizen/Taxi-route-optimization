import networkx as nx

def build_graph(df):
    G = nx.Graph()

    for _, row in df.iterrows():
        G.add_edge(
            row['source'],
            row['destination'],
            weight=row['distance']
        )
    return G


def get_optimal_route(df, start, end):
    G = build_graph(df)

    try:
        return nx.shortest_path(G, start, end, weight='weight')
    except:
        return []