import math

def create_board():
    return [ " " for _ in range(9) ]

def print_board(board):
    for row in range(3):
        print(board[3 * row], board[3 * row + 1], board[3 * row + 2], sep=" | ")
        print("_______________")

def is_winner(board, turn):
    combos = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [6, 4, 2]
    ]

    for combo in combos:
        if board[combo[0]] == turn and board[combo[1]] == turn and board[combo[2]] == turn:
            return True
    return False

def is_draw(board):
    return " " not in board

def minimax(board, depth, is_maximizing, alpha, beta):
    if is_winner(board, "X"):
        return 10 - depth
    if is_winner(board, "O"):
        return depth - 10
    if is_draw(board):
        return 0
    
    if is_maximizing:
        max_eval = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                eval = minimax(board, depth + 1, not is_maximizing, alpha, beta) 
                board[i] = " "

                max_eval = max(max_eval, eval)
                if max_eval > alpha:
                    alpha = max_eval
                if beta <= alpha:
                    break
        return max_eval
                    
    else:
        min_eval = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                eval = minimax(board, depth + 1, not is_maximizing, alpha, beta)
                board[i] = " "
                min_eval = min(min_eval, eval)

                if min_eval < beta:
                    beta = min_eval
                if beta <= alpha:
                    break
        return min_eval

def find_best_move(board):
    best_eval = -math.inf
    best_move = -1

    for  i in range(9):
        if board[i] == " ":
            board[i] = "X"
            eval = minimax(board, 0, True, -math.inf, math.inf)
            board[i] = " "
            if eval > best_eval:
                best_eval = eval
                best_move = i
    return best_move
if __name__ == "__main__":
    board = create_board()

    while True:
        print_board(board)
        user = int(input("Enter your Move"))

        while board[user] != " ":
            user = int(input("INVALID MOVE"))
        board[user] = "O"

        if is_winner(board, "O"):
            print_board(board)
            print("YOU WIN")
            break
        if is_draw(board):
            print_board(board)
            print("DRAW")
            break

        aimove = find_best_move(board)
        board[aimove] = "X"

        if is_winner(board, "X"):
            print_board(board)
            print("AI WINS")
            break
        if is_draw(board):
            print_board(board)
            print("DRAW")
            break
