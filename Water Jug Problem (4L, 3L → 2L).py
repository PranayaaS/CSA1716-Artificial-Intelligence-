from collections import deque

def water_jug():
    visited = set()
    queue = deque([((0, 0), [])])

    while queue:
        (x, y), path = queue.popleft()

        if x == 2 or y == 2:
            path.append((x, y))
            print("Solution Path:")
            for state in path:
                print(state)
            return

        if (x, y) in visited:
            continue

        visited.add((x, y))

        next_states = [
            (4, y),
            (x, 3),
            (0, y),
            (x, 0),
            (x - min(x, 3 - y), y + min(x, 3 - y)),
            (x + min(y, 4 - x), y - min(y, 4 - x))
        ]

        for state in next_states:
            queue.append((state, path + [(x, y)]))

water_jug()