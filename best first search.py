from queue import PriorityQueue

def best_first_search(graph, start, goal, heuristics):
    visited = set()
    pq = PriorityQueue()

    pq.put((heuristics[start], [start]))

    print(f"Starting Best First Search from {start} to {goal}\n")

    while not pq.empty():
        heuristic_value, path = pq.get()
        node = path[-1]

        print(f"Expanding node: {node} with heuristic value: {heuristic_value}")
        print(f"Current path: {' -> '.join(path)}")

        if node == goal:
            print("\nGoal reached!")
            return path

        if node not in visited:
            visited.add(node)

            neighbors = graph.get(node, [])
            print(f"Neighbors to explore: {neighbors}")

            for neighbor in neighbors:
                if neighbor not in visited:
                    new_path = path + [neighbor]
                    print(f"Adding neighbor {neighbor} to queue")
                    pq.put((heuristics[neighbor], new_path))

            print(f"Queue size: {pq.qsize()}\n")

    print("No path found.")
    return None


if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['F'],
        'F': []
    }

    heuristics = {
        'A': 6,
        'B': 4,
        'C': 2,
        'D': 7,
        'E': 1,
        'F': 0
    }

    start_node = 'A'
    goal_node = 'F'

    path = best_first_search(
        graph, start_node, goal_node, heuristics
    )

    if path:
        print("Final path:", " -> ".join(path))
