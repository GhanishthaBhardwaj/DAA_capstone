import heapq


def build_graph(roads):
    graph = {}
    for source, destination, distance in roads:
        if distance < 0:
            raise ValueError("Dijkstra needs non-negative distances.")
        graph.setdefault(source, []).append((destination, distance))
        graph.setdefault(destination, []).append((source, distance))
    return graph


def dijkstra(graph, start):
    if start not in graph:
        raise ValueError("Unknown location: " + str(start))
    distances = {location: float("inf") for location in graph}
    previous = {location: None for location in graph}
    distances[start] = 0
    queue = [(0, start)]
    while queue:
        current_distance, current = heapq.heappop(queue)
        # old entry
        if current_distance > distances[current]:
            continue
        for neighbor, road_length in graph[current]:
            new_distance = current_distance + road_length
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current
                heapq.heappush(queue, (new_distance, neighbor))
    return distances, previous


def get_path(previous, start, target):
    path = []
    current = target
    while current is not None:
        path.append(current)
        if current == start:
            path.reverse()
            return path
        current = previous.get(current)
    return []
