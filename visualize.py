import matplotlib.pyplot as plt
import networkx as nx
import contextily as ctx
import numpy as np
import geopandas as gpd
from shapely.geometry import Point
from matplotlib.lines import Line2D


def draw_graph(df, rl_route=None, optimal_route=None):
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

    nodes = list(G.nodes())

    np.random.seed(42)
    coords = {}
    base_lat = 48.8566
    base_lon = 2.3522

    for node in nodes:
        coords[node] = (
            base_lon + np.random.uniform(-0.05, 0.05),
            base_lat + np.random.uniform(-0.05, 0.05)
        )

    gdf_nodes = gpd.GeoDataFrame(
        geometry=[Point(lon, lat) for lon, lat in coords.values()],
        crs="EPSG:4326"
    ).to_crs(epsg=3857)

    projected_coords = {
        node: (geom.x, geom.y)
        for node, geom in zip(nodes, gdf_nodes.geometry)
    }

    fig, ax = plt.subplots(figsize=(14, 9))

    xs = [p[0] for p in projected_coords.values()]
    ys = [p[1] for p in projected_coords.values()]
    margin_x = (max(xs) - min(xs)) * 0.15 if max(xs) > min(xs) else 1000
    margin_y = (max(ys) - min(ys)) * 0.15 if max(ys) > min(ys) else 1000

    ax.set_xlim(min(xs) - margin_x, max(xs) + margin_x)
    ax.set_ylim(min(ys) - margin_y, max(ys) + margin_y)

    ctx.add_basemap(
        ax,
        source=ctx.providers.OpenStreetMap.Mapnik,
        crs="EPSG:3857"
    )

    if optimal_route and len(optimal_route) > 1:
        opt_edges = [(optimal_route[i], optimal_route[i + 1]) for i in range(len(optimal_route) - 1)]
        opt_art = nx.draw_networkx_edges(
            G,
            projected_coords,
            edgelist=opt_edges,
            edge_color="#ff2d2d",
            width=6,
            alpha=0.95,
            ax=ax
        )
        if opt_art is not None:
            opt_art.set_zorder(4)

    if rl_route and len(rl_route) > 1:
        rl_edges = [(rl_route[i], rl_route[i + 1]) for i in range(len(rl_route) - 1)]
        rl_art = nx.draw_networkx_edges(
            G,
            projected_coords,
            edgelist=rl_edges,
            edge_color="#00b7ff",
            width=4,
            alpha=0.9,
            style="dashed",
            ax=ax
        )
        if rl_art is not None:
            rl_art.set_zorder(5)

    def draw_point(node, color, label, xshift=0, yshift=0):
        if node in projected_coords:
            x, y = projected_coords[node]
            ax.scatter(
                x, y,
                s=220,
                c=color,
                edgecolors="black",
                linewidths=1.2,
                zorder=7
            )
            ax.text(
                x + xshift, y + yshift,
                label,
                fontsize=11,
                fontweight="bold",
                color="white",
                ha="center",
                va="center",
                bbox=dict(
                    facecolor=color,
                    alpha=0.85,
                    boxstyle="round,pad=0.25",
                    edgecolor="none"
                ),
                zorder=8
            )

    if optimal_route and len(optimal_route) > 0:
        draw_point(optimal_route[0], "#1fbf4a", "START", xshift=250, yshift=250)
        draw_point(optimal_route[-1], "#ff9f1a", "END (OPT)", xshift=250, yshift=250)

    if rl_route and len(rl_route) > 0:
        draw_point(rl_route[0], "#1fbf4a", "START", xshift=250, yshift=-250)
        draw_point(rl_route[-1], "#ffd400", "END (RL)", xshift=250, yshift=-250)

    legend_items = [
        Line2D([0], [0], color="#ff2d2d", lw=6, label="Optimal Route"),
        Line2D([0], [0], color="#00b7ff", lw=4, ls="--", label="RL Route"),
        Line2D([0], [0], marker="o", color="w", label="Start",
               markerfacecolor="#1fbf4a", markeredgecolor="black", markersize=12),
        Line2D([0], [0], marker="o", color="w", label="End",
               markerfacecolor="#ff9f1a", markeredgecolor="black", markersize=12),
    ]
    ax.legend(handles=legend_items, loc="lower left", frameon=True, framealpha=0.9)

    ax.set_axis_off()
    plt.title("RL vs Optimal Route", fontsize=16, fontweight="bold")
    plt.tight_layout()
    plt.show()