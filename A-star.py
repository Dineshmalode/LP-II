# A* Algorithm
import heapq

def astar(graph, start, goal, h):
    open_list = [(0, start)]
    g = {start: 0}
    parent = {start: None}

    while open_list:
        f, current = heapq.heappop(open_list)

        print(f"Selected: {current} (f={f})")

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1]

        for neighbor, cost in graph[current].items():
            new_g = g[current] + cost

            if neighbor not in g or new_g < g[neighbor]:
                g[neighbor] = new_g
                f = new_g + h[neighbor]
                heapq.heappush(open_list, (f, neighbor))
                parent[neighbor] = current

                print(f"  {neighbor}: g={new_g}, h={h[neighbor]}, f={f}")

    return None


graph = {
    'S': {'A': 1, 'B': 4},
    'A': {'B': 2, 'G': 5},
    'B': {'G': 1},
    'G': {}
}
h = {'S': 7, 'A': 6, 'B': 2, 'G': 0}

path = astar(graph, 'S', 'G', h)
print("Path:", path)