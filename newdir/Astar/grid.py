import math
import heapq

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(grid, start, end):
    x1, y1 = start
    xn, yn = end

    parent = {}

    g_score = {
        (x1, y1): grid[x1][y1]
    }

    open_heap = [
        (grid[x1][y1] + heuristic(start, end), grid[x1][y1], start)
    ]

    while open_heap:
        f, g, node = heapq.heappop(open_heap)

        if node == end:
            path = []
            cur = node
            while cur in parent:
                path.append(cur)
                cur = parent[cur]
            path.reverse()

            return (path, g_score[node], g_score)
        
        neighbours = [
            (node[0] + 1, node[1]),
            (node[0] - 1, node[1]),
            (node[0], node[1] + 1),
            (node[0], node[1] - 1)
        ]

        for neighbour in neighbours:
            x, y = neighbour

            if x >= 0 and x < len(grid) and y >= 0 and y < len(grid[1]) and grid[x][y] != -1:
                tent_g = g_score[node] + grid[x][y]

                if tent_g < g_score.get(neighbour, math.inf):
                    parent[neighbour] = node
                    g_score[neighbour] = tent_g
                    new_f = tent_g + heuristic(neighbour, end)
                    heapq.heappush(open_heap, (new_f, tent_g, neighbour))
    return None, None, None

grid = [
[ 1, 1, 1, 1, 1 ],
[ 1, -1, -1, -1, 1 ],
[ 1,  1,  1, -1, 1 ],
[ -1, -1, 1, -1, 1 ],
[ 1,  1, 1,  1, 1 ]
]
    
path, cost, g_score = astar(grid, (0, 0), (4, 4))
print(path)