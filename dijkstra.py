import networkx as nx

def get_shortest_path(df, start, end):
    G = nx.Graph()

    for _, row in df.iterrows():
        G.add_edge(row['source'], row['destination'], weight=row['distance'])

    return nx.shortest_path(G, source=start, target=end, weight='weight')