from algorithms.dijkstra import dijkstra, get_path


# approximate route, may not be shortest
def nearest_neighbor(graph, locations, start="Warehouse"):
    unvisited = []
    for location in locations:
        if location not in graph:
            raise ValueError("Unknown location: " + str(location))
        if location != start and location not in unvisited:
            unvisited.append(location)
    route = [start]
    road_path = [start]
    total_distance = 0
    current = start
    while unvisited:
        distances, previous = dijkstra(graph, current)
        nearest = unvisited[0]
        for location in unvisited:
            if distances[location] < distances[nearest]:
                nearest = location
        if distances[nearest] == float("inf"):
            raise ValueError("No road leads to: " + ", ".join(unvisited))
        total_distance += distances[nearest]
        road_path += get_path(previous, current, nearest)[1:]
        route.append(nearest)
        unvisited.remove(nearest)
        current = nearest
    # go back
    if current != start:
        distances, previous = dijkstra(graph, current)
        total_distance += distances[start]
        road_path += get_path(previous, current, start)[1:]
        route.append(start)
    return route, total_distance, road_path
