import random

board = [" " for _ in range(9)]

def print_board():
    print()
    print(board[0] + "|" + board[1] + "|" + board[2])
    print("-+-+-")
    print(board[3] + "|" + board[4] + "|" + board[5])
    print("-+-+-")
    print(board[6] + "|" + board[7] + "|" + board[8])
    print()

def check_winner(player):
    wins = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for combo in wins:
        if all(board[i] == player for i in combo):
            return True
    return False

print("Tic Tac Toe")

while True:

    print_board()

    player = int(input("Enter position (1-9): ")) - 1

    if board[player] != " ":
        print("Position already taken!")
        continue

    board[player] = "X"

    if check_winner("X"):
        print_board()
        print("You Win!")
        break

    empty = [i for i in range(9) if board[i] == " "]

    if not empty:
        print_board()
        print("Draw!")
        break

    ai_move = random.choice(empty)
    board[ai_move] = "O"

    if check_winner("O"):
        print_board()
        print("AI Wins!")
        break