import random
from typing import *
class Node:
    def __init__(self, name):
        self.val = name
        self.f = 0
        self.g = 0
        self.h = random.uniform(1, 20)
        self._isSource = False
        self._isDestination = False
    
    def setAsSource(self):
        self._isSource = True

    def setAsDestination(self):
        self._isDestination = True
        self.h = 0
    def __repr__(self):
        return f"NODE({self.val})"

class Edge:
    def __init__(self, u, v, c):
        self.source = u
        self.destination = v
        self.cost = c
    def __repr__(self):
        return f"EDGE ({self.source}) --{self.cost}--> ({self.destination})"


class Graph:
    def __init__(self):
        self.nE = 0
        self.nV = 0
        self.adjList = {}
        self.nodes = []
        self.edges = []
        self.nodeMap: Dict[str, Node] = {}
    
    def __repr__(self):
        return f"ADJ LIST : {self.adjList}"

    def addEdge(
            self,
            u : str,
            v : str,
            c : int
    ):
        source = None
        if u == v:
            raise Exception("Source and destination cannot be the same")
        if u not in self.nodeMap:
            self.nodeMap[u] = Node(u)
            self.nodes.append(self.nodeMap[u])
            self.nV += 1
        if v not in self.nodeMap:
            self.nodeMap[v] = Node(v) 
            self.nodes.append(self.nodeMap[v])
            self.nV += 1
        newEdge = Edge(self.nodeMap[u], self.nodeMap[v], c)
        self.edges.append(newEdge)
        self.adjList[u] = newEdge
        self.nE += 1
        
    def AStar(
        self, 
        source: str,
        destination: str        
    ):
        self.nodeMap[source].setAsSource()
        self.nodeMap[destination].setAsDestination()
        pass

        
if __name__ == "__main__":
    g = Graph()
    g.addEdge("a", "b", 10)
    g.addEdge("b", "c", 20)
    print(g)