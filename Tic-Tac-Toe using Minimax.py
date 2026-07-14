def print_board(board):
    for row in board:
        print(row)

def check_winner(board, player):
    for row in board:
        if all(cell == player for cell in row):
            return True

    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2-i] == player for i in range(3)):
        return True

    return False

board = [
    ["X","X","X"],
    ["O"," ","O"],
    [" "," "," "]
]

print_board(board)

if check_winner(board, "X"):
    print("X Wins")
elif check_winner(board, "O"):
    print("O Wins")
else:
    print("Draw")