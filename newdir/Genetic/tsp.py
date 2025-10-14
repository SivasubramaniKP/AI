import random
from itertools import permutations

NODES = 5
GENE_POOL_SIZE = 100

adj_matrix = [
    [0, 10, 8, 9, 7],
    [10, 0, 10, 5, 6],
    [8, 10, 0, 8, 9],
    [9, 5, 8, 0, 6],
    [7, 6, 9, 6, 0]
]

def create_gene():
    perms = permutations("01234", 5)
    perms = list(perms)
    sample = perms[random.randint(0, len(perms) - 1)]
    return [ int(x)  for x in sample ]


def create_gene_pool():
    gene_pool = []
    for i in range(GENE_POOL_SIZE):
        gene_pool.append(create_gene())
    return gene_pool

def fitness_function(gene):
    cost = 0
    for i in range(1, NODES):
        u = gene[i-1]
        v = gene[i]
        cost += adj_matrix[u][v]
    cost += adj_matrix[gene[-1]][gene[0]]
    max_val = 0
    for row in adj_matrix:
        max_val += max(row)
    return max_val - cost        

def tournament_selection(gene_pool):
    new_gene_pool = []
    while len(new_gene_pool) < GENE_POOL_SIZE:
        gene1, gene2 = random.sample(gene_pool, 2)
        if fitness_function(gene1) > fitness_function(gene2):
            new_gene_pool.append(gene1)
        else:
            new_gene_pool.append(gene2)
    return new_gene_pool

def crossover(gene1, gene2, point = 3):
    point = random.randint(0, NODES - 1)
    p11, p12 = gene1[:point], gene1[point:]
    p21, p22 = gene2[:point], gene2[point:]

    g1, g2 = p11+p22, p21+p12
    if len(set(gene1)) == len(g1) and len(set(g2)) == len(gene2):
        return g1,g2
    return gene1, gene2

def mutate(gene):
    if random.random() < 0.05:
        gene[random.randint(0, NODES - 1)] = random.randint(0,  NODES - 1)
        
import math
def genetic():
    gene_pool = create_gene_pool()
    soln, cost = [], -1
    for iter in range(1000):
        for gene in gene_pool:
            if fitness_function(gene) > cost:
                cost = fitness_function(gene)
                soln = gene
        
        new_gene_pool = tournament_selection(gene_pool)
        new_pool = []
        while len(new_pool) < GENE_POOL_SIZE:
            gene1, gene2 = random.sample(new_gene_pool, 2)
            new1, new2 = crossover(gene1, gene2)
            new_pool.append(new1)
            new_pool.append(new2)
        gene_pool = new_pool
    return soln, cost

if __name__ == "__main__":
    print(genetic())
