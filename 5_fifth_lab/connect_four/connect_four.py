ROWS = 6
COLS = 7

board = [["-"] * COLS for i in range(ROWS)]


def print_board():
    print("\n1 2 3 4 5 6 7")

    for row in board:
        print(" ".join(row))

    print()


def valid_moves():
    return [c for c in range(COLS) if board[0][c] == "-"]


def make_move(col, player):

    for row in range(ROWS - 1, -1, -1):

        if board[row][col] == "-":
            board[row][col] = player
            return row


def winner(player):

    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]

    for r in range(ROWS):
        for c in range(COLS):
            for dr, dc in directions:

                end_r = r + 3 * dr
                end_c = c + 3 * dc

                if 0 <= end_r < ROWS and 0 <= end_c < COLS:

                    if all(board[r + i*dr][c + i*dc] == player
                           for i in range(4)):
                        return True

    return False


def evaluate():

    score = 0

    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]

    for r in range(ROWS):
        for c in range(COLS):
            for dr, dc in directions:

                end_r = r + 3 * dr
                end_c = c + 3 * dc

                if 0 <= end_r < ROWS and 0 <= end_c < COLS:

                    window = [
                        board[r + i*dr][c + i*dc]
                        for i in range(4)
                    ]

                    if window.count("O") == 3 and window.count("-") == 1:
                        score += 100

                    elif window.count("O") == 2 and window.count("-") == 2:
                        score += 10

                    if window.count("X") == 3 and window.count("-") == 1:
                        score -= 120

                    elif window.count("X") == 2 and window.count("-") == 2:
                        score -= 10

    return score


def alpha_beta(depth, alpha, beta, maximizing):

    if winner("O"):
        return 100000 + depth

    if winner("X"):
        return -100000 - depth

    if not valid_moves():
        return 0

    if depth == 0:
        return evaluate()

    if maximizing:

        value = float("-inf")

        for col in valid_moves():

            row = make_move(col, "O")

            score = alpha_beta(depth - 1, alpha, beta, False)

            board[row][col] = "-"

            value = max(value, score)
            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return value

    else:

        value = float("inf")

        for col in valid_moves():

            row = make_move(col, "X")

            score = alpha_beta(depth - 1, alpha, beta, True)

            board[row][col] = "-"

            value = min(value, score)
            beta = min(beta, value)

            if alpha >= beta:
                break

        return value


def best_move():

    best_score = float("-inf")
    move = -1

    for col in valid_moves():

        row = make_move(col, "O")

        score = alpha_beta(3, float("-inf"), float("inf"), False)

        board[row][col] = "-"

        if score > best_score:
            best_score = score
            move = col

    return move


print("CONNECT FOUR")
print("Human: X")
print("Computer: O")

print_board()

while True:

    try:
        col = int(input("Enter column (1-7): ")) - 1
    except ValueError:
        print("Invalid input")
        continue

    if col not in valid_moves():
        print("Invalid move")
        continue

    make_move(col, "X")

    print_board()

    if winner("X"):
        print("Human wins")
        break

    if not valid_moves():
        print("Draw")
        break

    col = best_move()

    make_move(col, "O")

    print("Computer chooses column:", col + 1)

    print_board()

    if winner("O"):
        print("Computer wins")
        break

    if not valid_moves():
        print("Draw")
        break