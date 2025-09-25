
import random

BOARD_SIZE = 8
N = 4
def heuristic(board):

    h = 0

    for i in range(N):
        for j in range(i+1, N):

            if board[i] == board[j]:
                h += 1
            
            if abs(board[i] - board[j]) == abs(i-j):
                h += 1

    return h

def find_best_neighbour(state):
    best_stae = list(state)
    best_h = heuristic(state)

    for row in range(N):
        for col in range(N):
            
            if col != state[row]:
                neighbour = list(state)
                neighbour[row] = col
                h = heuristic(neighbour)

                if h < best_h:
                    best_h = h
                    best_stae = neighbour
    return best_stae, best_h


def hill_climbing():
    state = [ random.randint(0, N-1) for _ in range(N) ]
    h = heuristic(state)


    while True:
        if h == 0:
            return state
        neighbour, neighbour_h = find_best_neighbour(state)

        if neighbour_h >= h:
            print("LOCAL MAXIMUM REACHED!")
            state = [ random.randint(0, N-1) for _ in range(N) ]
            continue
        state, h = neighbour, neighbour_h


        
def print_board(state):
    for row in range(N):
        line = ""
        for col in range(N):
            if state[row] == col:
                line += "Q "
            else:
                line += " . "

        print(line)
    print()

if __name__ == "__main__":
    res = hill_climbing()
    print(res)
    
