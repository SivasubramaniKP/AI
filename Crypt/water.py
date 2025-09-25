from collections import deque

def water_jug(A, B, C):

    visited = set()
    queue = deque()

    queue.append((0, 0, []))

    while queue:
        x, y, path = queue.popleft()
        if x == C or y == C:
            return path + [(x,y)]
        

        if (x, y) in visited:
            continue

        visited.add((x, y))

        moves = [
            (A, y),
            (x, B),
            (0, y),
            (x, 0),
            (x-min(x, B-y), y+min(x, B-y)),
            (x+min(y, A-x), y-min(y, A-x))
        ]

        for move in moves:
            print(move)
            if move not in visited:
                queue.append((move[0], move[1], path+[(x, y)]))
    return None


steps = water_jug(4, 3, 2)
print(steps)
        
