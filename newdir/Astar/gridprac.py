
import heapq

def heuristic(start, end):
    return abs(start[0] - end[0]) + abs(start[1] - end[1])


def astar(grid, start, end):
    g_score = {}
    g_score[start] = grid[start[0]][start[1]]
    parent = {}

    open_list = [
        (g_score[start] + heuristic(start, end), g_score[start], start)
    ]

    while open_list:
        f, g, node = heapq.heappop(open_list)

        if node == end:
            path = []
            cur = node
            while cur in parent:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            return path, g_score[end]

        neighbours = [
            (node[0] + 1, node[1]),
            (node[0] - 1, node[1]),
            (node[0], node[1] + 1),
            (node[0], node[1] - 1)
        ]
        import  math
        for neighbour in neighbours:
            x, y = neighbour
            if x >= 0 and x < len(grid) and y >= 0 and y < len(grid[0]) and grid[x][y] != -1:
                tent_g = g_score[node] + grid[x][y]
                if tent_g < g_score.get(neighbour, math.inf):
                    new_g = tent_g
                    new_f = new_g + heuristic(neighbour, end)
                    g_score[neighbour] = tent_g
                    parent[neighbour] = node
                    heapq.heappush(open_list, (new_f, new_g, neighbour))
    return None,None
if __name__ == "__main__":
    grid = [
[ 1, 1, 1, 1, 1 ],
[ 1, -1, -1, -1, 1 ],
[ 1,  1,  1, -1, 1 ],
[ -1, -1, 1, -1, 1 ],
[ 1,  1, 1,  1, 1 ]
    ]

    print(astar(grid, (0,0), (4,4)))
