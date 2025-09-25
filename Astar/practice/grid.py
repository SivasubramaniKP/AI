import heapq
import math


def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(grid, start, end):

    startx, starty = start
    g_score = {}
    g_score[start] = grid[startx][starty]

    open_heap = [ ( grid[startx][starty] + heuristic(start, end), grid[startx][starty], start ) ]

    Parent = {}

    while open_heap:
        f, g, node = heapq.heappop(open_heap)

        if node == end:

            path = []
            total_cost = g_score[node]

            while node in Parent:
                path.append(node)
                node = Parent[node]
            path.append(start)
            path.reverse()

            return path, total_cost, g_score

        neighbours = [
            (node[0] + 1, node[1]),
            (node[0] - 1, node[1]),
            (node[0], node[1] + 1),
            (node[0], node[1] - 1),
        ]
        
        for neighbour in neighbours:
            x, y = neighbour

            if x >= 0 and x < len(grid) and y >= 0 and y < len(grid[0]) and grid[x][y] != -1:
                print(g_score)
                tent_g = g_score[node] + grid[x][y]
                if tent_g < g_score.get(neighbour, math.inf):
                    Parent[neighbour] = node
                    g_score[neighbour] = tent_g
                    newF = tent_g + heuristic(neighbour, end) 
                    heapq.heappush(open_heap, (newF, tent_g, neighbour))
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