from collections import deque
from rules import get_connections

def bfs(origin, destination):
    queue = deque([(origin, [origin])])
    visited = set()

    while queue:
        current_station, path = queue.popleft()
        if current_station == destination:
            return path

        if current_station not in visited:
            visited.add(current_station)

            for neighbor in get_connections(current_station):
                new_path = path + [neighbor]
                queue.append((neighbor, new_path))

    return None