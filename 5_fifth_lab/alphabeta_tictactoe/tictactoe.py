board = ["-"] * 9


def print_board():

    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))

    print()


def winner(player):

    combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in combinations:

        if board[a] == board[b] == board[c] == player:
            return True

    return False


def alpha_beta(depth, alpha, beta, maximizing):

    if winner("O"):
        return 10 - depth

    if winner("X"):
        return depth - 10

    if "-" not in board:
        return 0

    if maximizing:

        value = float("-inf")

        for i in range(9):

            if board[i] == "-":

                board[i] = "O"

                score = alpha_beta(
                    depth + 1, alpha, beta, False
                )

                board[i] = "-"

                value = max(value, score)
                alpha = max(alpha, value)

                if alpha >= beta:
                    break

        return value

    else:

        value = float("inf")

        for i in range(9):

            if board[i] == "-":

                board[i] = "X"

                score = alpha_beta(
                    depth + 1, alpha, beta, True
                )

                board[i] = "-"

                value = min(value, score)
                beta = min(beta, value)

                if alpha >= beta:
                    break

        return value


def best_move():

    best_score = float("-inf")
    move = -1

    for i in range(9):

        if board[i] == "-":

            board[i] = "O"

            score = alpha_beta(
                0, float("-inf"), float("inf"), False
            )

            board[i] = "-"

            if score > best_score:
                best_score = score
                move = i

    return move


print("TIC TAC TOE")
print("Human: X")
print("Computer: O")

print_board()

while True:

    move = int(input("Enter position (1-9): ")) - 1

    if move < 0 or move >= 9 or board[move] != "-":
        print("Invalid move")
        continue

    board[move] = "X"

    print_board()

    if winner("X"):
        print("Human wins")
        break

    if "-" not in board:
        print("Draw")
        break

    move = best_move()

    board[move] = "O"

    print("Computer chooses:", move + 1)

    print_board()

    if winner("O"):
        print("Computer wins")
        break

    if "-" not in board:
        print("Draw")
        break