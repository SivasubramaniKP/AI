import heapq

class Graph:
    def __init__(self):
        self.adjlist = {}

    def add_edge(self, u, v, cost):
        if u not in self.adjlist:
            self.adjlist[u] = [(v, cost)]
        else:
            self.adjlist[u].append((v, cost))

        if v not in self.adjlist:
            self.adjlist[v] = []
    def astar(self, start, end, heuristic):
        if start not in self.adjlist or end not in self.adjlist:
            raise Exception("SOURCE OR DESTINATION NOT FOUND")
        
        if not heuristic:
            h = { key: 0 for key in self.adjlist }
        else:
            h = heuristic
        
        Parent = { node: None for node in self.adjlist }

        PQ = [ (h[start], start, 0, None) ]
        heapq.heapify(PQ)
        Visited = set()

        while PQ:
            f, node, g, parent = heapq.heappop(PQ)
            
            if node in Visited:
                continue
            Visited.add(node)
            Parent[node] = parent

            if node == end:
                path = []
                temp = end

                while temp is not None:
                    path.append(temp)
                    temp = Parent[temp]

                path.reverse()
                return path, g
            for dest, cost in self.adjlist[node]:
                if dest not in Visited:
                    newG = g + cost
                    newF = newG + heuristic[dest]
                    heapq.heappush(PQ, (newF, dest, newG, node))
        return None


if __name__ == "__main__":
    g = Graph()
    with open("input.txt", "r") as f:
        while True:
            line = f.readline()
            if not line:
                break
            u, v, c = line.split(" ")
            g.add_edge(u, v, int(c))
    H = {
        "A" :  10,
        "B" :   8,
        "C" : 5,
        "D" : 7,
        "E" : 3,
        "F" : 6,
        "G" : 5,
        "H" : 3,
        "I" : 1,
        "J" : 0
    }
    print(g)
    print(g.astar("A", "J", H))