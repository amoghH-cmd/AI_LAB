graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 1)],
    'C': [('F', 5)],
    'D': [],
    'E': [('G', 2)],
    'F': [('G', 2)],
    'G': []
}

h = {
    'A': 5,
    'B': 4,
    'C': 4,
    'D': 3,
    'E': 2,
    'F': 2,
    'G': 0
}

def astar(start, goal):
    open_list = [(h[start], 0, start, [start])]
    closed_list = set()

    while open_list:
        open_list.sort()

        f, g, current, path = open_list.pop(0)

        if current == goal:
            print("Path:", path)
            print("Cost:", g)
            return

        if current in closed_list:
            continue

        closed_list.add(current)

        for neighbor, cost in graph[current]:
            if neighbor not in closed_list:
                new_g = g + cost
                new_f = new_g + h[neighbor]

                open_list.append((new_f, new_g, neighbor, path + [neighbor]))

    print("No path found")

start = input("Enter start node: ").upper()
goal = input("Enter goal node: ").upper()

astar(start, goal)