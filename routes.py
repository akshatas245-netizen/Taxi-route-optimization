import numpy as np

def nearest_neighbor_route(points):
    points = points.copy()
    route = [points.pop(0)]

    while points:
        last = route[-1]
        next_point = min(
            points,
            key=lambda p: np.linalg.norm(np.array(p) - np.array(last))
        )
        route.append(next_point)
        points.remove(next_point)

    return route


def haversine(p1, p2):
    R = 6371

    lat1, lon1 = np.radians(p1)
    lat2, lon2 = np.radians(p2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = np.sin(dlat / 2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2)**2
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))

    return R * c


def calculate_distance(route):
    return sum(
        haversine(route[i], route[i + 1])
        for i in range(len(route) - 1)
    )