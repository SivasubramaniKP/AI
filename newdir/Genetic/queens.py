
import random

MUTATION_PRB = 0.1
ITERATIONS = 100
GENE_POOL_SIZE = 100
N = 4

def generate_gene():
    return [ random.randint(0, N - 1) for i in range(N) ]

def create_gene_pool():
    pool = []
    for i in range(GENE_POOL_SIZE):
        pool.append(generate_gene())
    return pool

def count_attacks(gene):
    attacks = 0

    for i in range(N):
        for j in range(i+1, N):
            if gene[i] == gene[j]:
                attacks += 1
            if abs(gene[i] - gene[j]) == abs(i-j):
                attacks += 1
    return attacks
MAX_VAL = (N*(N-1))/2
def fitness_function(gene):
    max_value = (N*(N-1))/2
    return max_value - count_attacks(gene) 

def print_board(gene):
    for row in range(N):
        for col in range(N):
            if gene[row] == col:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()

def tournamet_selection(gene_pool):
    new_gene_pool = []
    while len(new_gene_pool) < GENE_POOL_SIZE:
        opp1, opp2 = random.smaple(gene_pool, 2)
        if fitness_function(opp1) > fitness_function(opp2):
            new_gene_pool.append(opp1)
        else:
            new_gene_pool.append(opp2)

    return new_gene_pool
def crossover(gene1, gene2, point=3):
    p11, p12 = gene1[:point] + gene1[point:]
    p21, p22 = gene2[:point] + gene2[point:]
    return p11+p22, p21+p12

def mutate(gene):
    if random.random() < 0.1:
        gene[random.randint(0, N-1)] = random.randint(0, N-1)

def genetic():
    gene_pool = create_gene_pool()

    for iter in range(ITERATIONS):
        
        for gene in gene_pool:
            if fitness_function(gene) == MAX_VAL:
                print_board(gene)
                return

        gene_pool = tournamet_selection(gene_pool)
        new_gene_pool = []
        while len(new_gene_pool) < GENE_POOL_SIZE:
            gene1, gene2 = random.sample(gene_pool, 2)
            new1, new2 = crossover(gene1, gene2)
            new_gene_pool.append(new1)
            new_gene_pool.append(new2)
        for gene in new_gene_pool:
            mutate(gene)
        gene_pool = new_gene_pool
            
if __name__ == "__main__":
    genetic()