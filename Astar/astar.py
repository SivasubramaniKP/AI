import heapq

class Graph:
    def __init__(self):
        self.adjList = {}
    
    def addEdge(self, source, destination, cost):
        if source not in self.adjList:
            self.adjList[source] = [[destination, cost]]
        else:
            self.adjList[source].append([destination, cost])
        if destination not in self.adjList:
            self.adjList[destination] = []
        
    def __repr__(self):
        return str(self.adjList)
    
    def Astar(self, source, destination, Heuristic):
        if source not in self.adjList or destination not in self.adjList:
            raise Exception("SOURCE OR DESTINATION NOT FOUND")
        if not Heuristic:
            h = { key: 0 for key in self.adjList }
        else:
            h = Heuristic
        Parent = { node: None for node in self.adjList }
        
        PQ = [(h[source], source, 0, None)]
        heapq.heapify(PQ)
        Visited = set()

        while PQ:
            f, node, g, par = heapq.heappop(PQ)
            
            if node in Visited:
                continue
            Visited.add(node)

            Parent[node] = par
            if node == destination:
                print(f"Parent : {Parent}")
                break
            for dest, cost in self.adjList[node]:
                if dest not in Visited:
                    newG = g + cost
                    newF = newG + h[dest]
                    heapq.heappush(PQ, (newF, dest, newG, node))
        return "NO PATH FOUND"




if __name__ == "__main__":
    g = Graph()
    with open("input.txt", "r") as f:
        while True:
            line = f.readline()
            if not line:
                break
            u, v, c = line.split(" ")
            g.addEdge(u, v, int(c))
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
    print(g.Astar("A", "J", H))