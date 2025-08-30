
# Implement an AI agent that plays the classic game of Tic-Tac-Toe against a human player. You can use algorithms like Minimax with or without Alpha-Beta Pruning to make the AI player unbeatable. This project will help you understand game theory and basic search algorithms.
import math

# Initialize board
board = [" " for _ in range(9)]

# Print the board
def print_board(board):
    for i in range(3):
        print("|".join(board[i*3:(i+1)*3]))
        if i < 2:
            print("-----")

# Check winner
def winner(board, player):
    win_cond = [(0,1,2), (3,4,5), (6,7,8),
                (0,3,6), (1,4,7), (2,5,8),
                (0,4,8), (2,4,6)]
    for a, b, c in win_cond:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

# Check draw
def is_draw(board):
    return " " not in board

# Minimax algorithm
def minimax(board, depth, is_maximizing):
    if winner(board, "O"):  # AI win
        return 1
    elif winner(board, "X"):  # Human win
        return -1
    elif is_draw(board):
        return 0

    if is_maximizing:  # AI's turn
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, depth+1, False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:  # Human's turn
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, depth+1, True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score

# Best move for AI
def best_move(board):
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move

# Main game loop
def play_game():
    print("Welcome to Tic-Tac-Toe! You are X, AI is O.")
    print_board(board)

    while True:
        # Human move
        move = int(input("Enter your move (0-8): "))
        if board[move] != " ":
            print("Invalid move. Try again.")
            continue
        board[move] = "X"

        print_board(board)
        if winner(board, "X"):
            print("You win! 🎉")
            break
        if is_draw(board):
            print("It's a draw! 🤝")
            break

        # AI move
        ai_move = best_move(board)
        board[ai_move] = "O"
        print("AI plays:")
        print_board(board)
        if winner(board, "O"):
            print("AI wins! 🤖")
            break
        if is_draw(board):
            print("It's a draw! 🤝")
            break

# Run the game
play_game()


