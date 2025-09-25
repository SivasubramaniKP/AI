import heapq
import math

def heuristic(a, b):

    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(grid, start, end):

    open_heap = [
        ((grid[start[0]][start[1]] + heuristic(start, end)),
        (grid[start[0]][start[1]]),
        start)
    ]


    came_from = {}

    g_score = {
        start: grid[start[0]][start[1]]
    }

    while open_heap:
        f, g, current = heapq.heappop(open_heap)

        if current == end:

            path = []
            total_cost = g_score[current]


            while current in came_from:
                path.append(current)
                current = came_from[current]
            
            path.append(start)
            path.reverse()
            return path, total_cost, g_score



        neighbours = [
            ( current[0] + 1, current[1] ),
            ( current[0] - 1, current[1] ),
            ( current[0], current[1] +  1),
            ( current[0], current[1] - 1 )
        ]

        for neighbour in neighbours:
            x, y = neighbour

            if x >= 0 and x < len(grid) and y >= 0 and y < len(grid[0]) and grid[x][y] != -1:
                print(neighbour)
                tent_g = g_score[current] + grid[x][y]

                if tent_g < g_score.get(neighbour, math.inf):
                    came_from[neighbour] = current
                    g_score[neighbour] = tent_g
                    f_score = tent_g + heuristic(neighbour, end)
                    heapq.heappush(open_heap, (f_score, tent_g, neighbour))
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