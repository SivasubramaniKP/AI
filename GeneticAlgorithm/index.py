import random
from collections import defaultdict
from typing import *

MUTATION_PROB = 0.1
ITERATIONS = 100
GENE_POOL_SIZE = 100
N = 4

def generateChromosomes():
    return [ random.randint(0, N-1) for _ in range(N) ]

def createGenePool():
    return [ generateChromosomes() for _ in range(GENE_POOL_SIZE) ] 

def attacks(chromosome):
    attacks = 0
    for i in range(N):
        for j in range(i+1, N):
            if chromosome[i] == chromosome[j]:
                attacks += 1
            elif abs(chromosome[i] - chromosome[j]) == abs(i-j):
                attacks += 1
    return attacks


def fitnessFunction(chromosome):
    maxAttacks = (N*(N-1))/2
    return maxAttacks-attacks(chromosome=chromosome)

def printBoard(chromosome):
    board = [ [ '*' for i in range(N) ] for _ in range(N) ]
    for i in range(N):
        board[i][chromosome[i]] = 'Q'
    print()

    for row in board:
        print(*row)

def rouletteWheelSelection(genes, fitness):
    totalFitness = sum(fitness)  
    pick = random.uniform(0, totalFitness)
    cur = 0
    for chromosome, fit in zip(genes, fitness):
        cur += fit
        if cur >= pick:
            return chromosome

def getFitGenes(genes, fitness):
    newGenePool = []
    for i in range(GENE_POOL_SIZE):
        newGenePool.append(rouletteWheelSelection(genes, fitness))
    return newGenePool

def crossover(chromosome1, chromosome2):
    crossoverPoint = random.randint(1, N-1)
    c1p1, c1p2 = chromosome1[:crossoverPoint], chromosome1[crossoverPoint:]
    c2p1, c2p2 = chromosome2[:crossoverPoint], chromosome2[crossoverPoint:]
    return c1p1+c2p2, c2p1+c1p2

def mutate(chromosome):
    pick = random.random()
    if pick <= MUTATION_PROB:
        bitToFlip = random.randint(0, N-1)
        newBit = random.randint(0, N-1)
        newChromosome = chromosome.copy()
        newChromosome[bitToFlip] = newBit
        return newChromosome
    return chromosome

def genetic(genePool):
    fitnessValues = []
    maxVal = (N*(N-1))/2
    for gene in genePool:
        if fitnessFunction(gene) == maxVal:
            print("SOLUTION FOUND")
            printBoard(gene)
            exit(0)
        fitnessValues.append(fitnessFunction(gene))
    crossOverPool = getFitGenes(genePool, fitnessValues)

    offSprings = []
    while len(offSprings) <= N:
        parent1, parent2 = random.choice(crossOverPool), random.choice(crossOverPool)
        offspring1, offspring2 = crossover(parent1, parent2)
        offspring1 = mutate(offspring1)
        offspring2 = mutate(offspring2)
        offSprings.append(offspring1)
        offSprings.append(offspring2)
    return offSprings
    
if __name__ == "__main__":
    genePool = createGenePool()
    for _ in range(ITERATIONS):
        genePool = genetic(genePool)
    print("SOLUTION NOT FOUND")
