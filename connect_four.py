import random

ROWS = 6
COLS = 7
EMPTY = 0
HUMAN = 1
COMPUTER = 2


def make_board():
    return [[EMPTY] * COLS for _ in range(ROWS)]


def print_board(board):
    print(" ".join(str(c) for c in range(COLS)))
    for row in board:
        print(" ".join([".", "X", "O"][cell] for cell in row))
    print()


def drop_piece(board, col, player):
    for row in range(ROWS - 1, -1, -1):
        if board[row][col] == EMPTY:
            board[row][col] = player
            return row
    return -1


def is_valid_col(board, col):
    return 0 <= col < COLS and board[0][col] == EMPTY


def check_win(board, player):
    # Horizontal
    for r in range(ROWS):
        for c in range(COLS - 3):
            if all(board[r][c + i] == player for i in range(4)):
                return True
    # Vertical
    for r in range(ROWS - 3):
        for c in range(COLS):
            if all(board[r + i][c] == player for i in range(4)):
                return True
    # Diagonal down-right
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            if all(board[r + i][c + i] == player for i in range(4)):
                return True
    # Diagonal down-left
    for r in range(ROWS - 3):
        for c in range(3, COLS):
            if all(board[r + i][c - i] == player for i in range(4)):
                return True
    return False


def is_draw(board):
    return all(board[0][c] != EMPTY for c in range(COLS))


def get_human_move(board):
    while True:
        try:
            col = int(input("Your move (column 0-6): "))
        except ValueError:
            print("Please enter a number between 0 and 6.")
            continue
        if not is_valid_col(board, col):
            print("Invalid or full column. Try again.")
            continue
        return col


def get_computer_move(board):
    # Win if possible
    for col in range(COLS):
        if is_valid_col(board, col):
            row = drop_piece(board, col, COMPUTER)
            if check_win(board, COMPUTER):
                board[row][col] = EMPTY
                return col
            board[row][col] = EMPTY

    # Block human win
    for col in range(COLS):
        if is_valid_col(board, col):
            row = drop_piece(board, col, HUMAN)
            if check_win(board, HUMAN):
                board[row][col] = EMPTY
                return col
            board[row][col] = EMPTY

    # Prefer center, then random
    preferred = [3, 2, 4, 1, 5, 0, 6]
    for col in preferred:
        if is_valid_col(board, col):
            return col

    return random.choice([c for c in range(COLS) if is_valid_col(board, c)])


def play():
    board = make_board()
    print("Connect Four — you are X, computer is O")
    print_board(board)

    while True:
        # Human turn
        col = get_human_move(board)
        drop_piece(board, col, HUMAN)
        print_board(board)
        if check_win(board, HUMAN):
            print("You win!")
            break
        if is_draw(board):
            print("It's a draw!")
            break

        # Computer turn
        col = get_computer_move(board)
        print(f"Computer plays column {col}")
        drop_piece(board, col, COMPUTER)
        print_board(board)
        if check_win(board, COMPUTER):
            print("Computer wins!")
            break
        if is_draw(board):
            print("It's a draw!")
            break


if __name__ == "__main__":
    play()
