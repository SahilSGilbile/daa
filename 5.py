def print_board(board):
    for row in board:
        print(" ".join(str(x) for x in row))
    print()


def is_safe(board, row, col, n):
    # Check column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper-left diagonal
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    # Check upper-right diagonal
    for i, j in zip(range(row, -1, -1), range(col, n)):
        if board[i][j] == 1:
            return False

    return True


def solve_n_queens(board, row, n):
    if row == n:
        print("Final N-Queens Matrix:")
        print_board(board)
        return True  # found a solution

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1
            if solve_n_queens(board, row + 1, n):
                return True
            board[row][col] = 0  # backtrack

    return False


def n_queens_with_first_placed(n, first_col=0):
    board = [[0 for _ in range(n)] for _ in range(n)]

    # Place the first queen manually
    board[0][first_col] = 1
    print(f"First Queen placed at (0, {first_col})\n")

    # Start solving from the next row
    if not solve_n_queens(board, 1, n):
        print("Solution does not exist.")


# Example Run
n = int(input("Enter number of Queens (N): "))
first_col = int(input(f"Enter column (0 to {n-1}) to place first Queen: "))
n_queens_with_first_placed(n, first_col)
