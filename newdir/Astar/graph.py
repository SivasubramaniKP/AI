import heapq
class Graph:
    def __init__(self):
        self.adjlist = {}
    
    def add_edge(self, u, v, c):
        if u not in self.adjlist:
            self.adjlist[u] = [(v, c)]
        else:
            self.adjlist[u].append((v, c))
        
        if v not in self.adjlist:
            self.adjlist[v] = []

    def __repr__(self):
        return str(self.adjlist)

    def Astar(self, source, destination, heuristic = {}):
        if heuristic == {}:
            for u in self.adjlist:
                heuristic[u] = 0

        if source not in self.adjlist.keys():
            raise Exception("SOURCE NOT FOUND")
        parent = {}
        open_list = [( 0 + heuristic[source], 0, source, None)]

        heapq.heapify(open_list)
        Visited = set()
        while open_list:
            f, g, node, par = heapq.heappop(open_list)

            if node in Visited:
                continue
            Visited.add(node)

            parent[node] = par

            if node == destination:
                path = []
                cur = node

                while cur != None:
                    path.append(cur)
                    cur = parent[cur] 
                path.reverse()

                return path, g


            for v, c in self.adjlist[node]:
                if v not in Visited:
                    new_g  = g + c
                    newf = new_g + heuristic[v] 
                    heapq.heappush(open_list, (newf, new_g, v, node))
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

    print(g)
    H = {
        "A" : 10,
        "B" : 8,
        "C" : 5,
        "D" : 7,
        "E" : 3,
        "F" : 6,
        "G" : 5,
        "H" : 3,
        "I" : 1,
        "J" : 0
    }
    print(g.Astar("A", "J", H))
