import random

BOARD_SIZE = 4
POOL_SIZE = 500


def generate_genes():
    return [ random.randint(0, BOARD_SIZE - 1) for k in range(BOARD_SIZE) ]

def generate_genepool():
    pool = []
    for i in range(POOL_SIZE):
        pool.append(generate_genes())
    return pool

def count_attacks(gene):
    attacks = 0
    for i in range(BOARD_SIZE):
        for j in range(i+1, BOARD_SIZE):
            if gene[i] == gene[j]:
                attacks += 1
            if abs(gene[i] - gene[j]) == abs(i - j):
                attacks += 1
    return attacks
                
MAX_ATTACKS = (BOARD_SIZE*(BOARD_SIZE-1))/2
def fitness_function(gene):
    max_attacks = (BOARD_SIZE*(BOARD_SIZE-1))/2
    return max_attacks - count_attacks(gene)

def print_board(gene):
    for i in range(BOARD_SIZE):
        word = ""
        for j in range(BOARD_SIZE):
            if gene[i] == j:
                print("Q ", end = " | ")
            else:
                print(" . ", end = " | ")
        print()

def roullete_wheel_selection(genes, fitness):
    total_fitness = sum(fitness)
    pick = random.randint(0, int(total_fitness))
    cur = 0
    
    for gene, fit in zip(genes, fitness):
        cur += fit
        if cur >= pick:
            return gene

def get_fit_genes(genes, fitness):
    new_gene_pool = []
    for i in range(POOL_SIZE):
        new_gene_pool.append(roullete_wheel_selection(genes, fitness))
    return new_gene_pool

def crossover(gene1, gene2, point):
     p11, p12 = gene1[:point], gene1[point:]
     p21, p22 = gene2[:point], gene2[point:]

     return p11+p22, p12+p21
MUTATION_PROB = 0.1
def mutate(gene):
    pick = random.random()
    if pick <= MUTATION_PROB:
        bit_to_flip = random.randint(0, BOARD_SIZE-1)
        new_val = random.randint(0, BOARD_SIZE-1)
        gene[bit_to_flip] = new_val
ITERATIONS = 1000
def genetic():
    gene_pool = generate_genepool()
    for i in range(ITERATIONS):
        fitness_values = []
        for gene in gene_pool:
            if fitness_function(gene) == MAX_ATTACKS:
                print_board(gene)
                return
            fitness_values.append(fitness_function(gene))

        crossover_pool = get_fit_genes(gene_pool, fitness_values)

        offsprings = []

        while len(offsprings) < POOL_SIZE:
            parent1, parent2 = random.choice(crossover_pool), random.choice(crossover_pool)
            offspring1, offspring2 = crossover(parent1, parent2, 3)
            mutate(offspring1)
            mutate(offspring2)
            offsprings.append(offspring1)
            offsprings.append(offspring2)
        gene_pool = offsprings

genetic()