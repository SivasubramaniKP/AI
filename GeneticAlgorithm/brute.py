

SQUARE_SIZE = 4

def _print_board(board):
    for row in board:
        for cell in row:
            if cell == "":
                print("_", end=" | ")
            else:
                print(cell, end=" | ")
        print()
    
    print()
    print()

def solve(board):
    
    rowSet = set()
    colSet = set()
    posDiag = set()
    negDiag = set()

    def backtrack(row):

        if row == SQUARE_SIZE:
            _print_board(board)
            return
        
        for col in range(SQUARE_SIZE):
            if col not in colSet and row+col not in posDiag and row-col not in negDiag:
                board[row][col] = "Q"
                colSet.add(col)
                posDiag.add(row+col)
                negDiag.add(row-col)

                backtrack(row+1)
                
                colSet.remove(col)
                posDiag.remove(col+row)
                negDiag.remove(row-col)
                board[row][col] = ""
    backtrack(0)

if __name__ == "__main__":
    board = [ [ "" for i in range(SQUARE_SIZE) ] for _ in range(SQUARE_SIZE) ]
    solve(board)