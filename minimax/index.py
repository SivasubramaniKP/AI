import math
def drawBoard(board):
    for i in range(3):
        print(board[3*i] + "|" + board[3*i+1] + "|" + board[3*i+2])
        if i < 2:
            print("______")
    
def _is_winner(board, player):
    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], 
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for combo in wins:
        if all(board[i] == player for i in combo):
            return True
    return False

def _is_draw(board):
    return " " not in board


def minimax(board, depth, is_maximizing, alpha, beta):
    if _is_winner(board, "X"):
        return 10 - depth
    if _is_winner(board, "O"):
        return depth - 10
    if _is_draw(board):
        return 0
    
    if is_maximizing:
        max_eval = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                eval = minimax(board, depth + 1, False, alpha, beta)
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
                eval = minimax(board, depth + 1, True, alpha, beta)
                board[i] = " "
                min_eval = min(min_eval, eval)
                beta = min(beta, min_eval)
                if alpha <= beta:
                    break
        return min_eval

def best_move(board):
    best_val = -math.inf
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            eval = minimax(board, 0, False, -math.inf, math.inf)
            board[i] = " "

            if eval > best_val:
                best_val = eval
                move = i

    return move

if __name__ == "__main__":
    board = [" "] * 9
    
    while True:
        drawBoard(board)

        human_move = int(input("Enter your move"))

        while board[human_move] != " ":
            human_move = int(input("INVALID MOVE"))
        board[human_move] = "O"


        if _is_winner(board, "O"):
            print("YOU WIN")
            drawBoard(board)
            break
        if _is_draw(board):
            print("DRAW")
            break


        ai_move = best_move(board)
        board[ai_move] = "X"

        if _is_winner(board, "X"):
            print("AI WINS")
            drawBoard(board)
            break
        
        if _is_draw(board):
            print("ITS A DRAW")
            break


