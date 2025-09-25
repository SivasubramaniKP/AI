import math
import heapq

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def asta(grid, start, end):
    startx, starty = start[0], start[1]

    openheap = [
        (grid[startx][starty] + heuristic(start, end), grid[startx][starty], start)
    ]
    g_score = {
        start: grid[startx][starty]
    }
    parent = {}

    while openheap:
        f, g, current = heapq.heappop(openheap)
        print(current)

        if current == end:
            path = []
            total_cost =  g_score[current]
            while current in parent:
                path.append(current)
                current = parent[current]
            
            path.append(start)
            path.reverse()
            return path, total_cost, g_score
        
        neighbours = [
            ( current[0] + 1, current[1] ),
            ( current[0] - 1, current[1] ),
            ( current[0], current[1] + 1 ),
            ( current[0], current[1] - 1),
        ]


        for neighbour in neighbours:

            x, y = neighbour

            if x >= 0 and x < len(grid) and y >= 0 and y < len(grid[0]) and grid[x][y] != -1:
                tent_g = g_score[current] + grid[x][y]
                if tent_g < g_score.get(neighbour, math.inf):

                    parent[neighbour] = current
                    g_score[neighbour] = tent_g
                    f_score = tent_g + heuristic(neighbour, end)
                    heapq.heappush(openheap, (f_score, g_score, neighbour ))
    return None, None, None

if __name__ == "__main__":
    grid = [
    [ 1, 1, 1, 1, 1 ],
    [ 1, -1, -1, -1, 1 ],
    [ 1,  1,  1, -1, 1 ],
    [ -1, -1, 1, -1, 1 ],
    [ 1,  1, 1,  1, 1 ]
    ]


    path, total_cost, _ = asta(grid, (0,0), (4,4))
    print(path)

