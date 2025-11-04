import math
import time

PLAYER_1 = "X"
PLAYER_2 = "O"
EMPTY = " "

WINNING_CONDITIONS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]

P2_WIN_SCORE = 10
P1_WIN_SCORE = -10
DRAW_SCORE = 0

def print_board(board: list[str]) -> None:
    print()
    print(" -----------------------------")
    print("BOARD INDEXES  |  CURRENT STATE")
    print(" -----------------------------")
    print(f"  1 | 2 | 3    |    {board[0]} | {board[1]} | {board[2]} ")
    print(" ---|---|---   |   ---|---|---")
    print(f"  4 | 5 | 6    |    {board[3]} | {board[4]} | {board[5]} ")
    print(" ---|---|---   |   ---|---|---")
    print(f"  7 | 8 | 9    |    {board[6]} | {board[7]} | {board[8]} ")
    print(" ---|---|---   |   ---|---|---")

def available_moves_maker(board: list[str]) -> list[int]:
    available_moves = []
    for i, v in enumerate(board):
        if v == EMPTY:
            available_moves.append(i)
    return available_moves


def check_three_in_a_row(board: list[str], player: str) -> bool:
    for condition in WINNING_CONDITIONS:
        if board[condition[0]] == player and board[condition[1]] == player and board[condition[2]] == player:
            return True
    return False

def check_draw(board: list[str]) -> bool:
    return EMPTY not in board

def score_board(board: list[str]) -> int:
    if check_three_in_a_row(board, PLAYER_1):
        return P2_WIN_SCORE

    if check_three_in_a_row(board, PLAYER_2):
        return P1_WIN_SCORE

    if check_draw(board):
        return DRAW_SCORE

    return 0


def minimax(board: list[str], is_maximizing_player: bool, alpha: float, beta: float) -> float:
    if check_three_in_a_row(board, PLAYER_1) or check_three_in_a_row(board, PLAYER_2) or check_draw(board):
        return float(score_board(board))

    available_moves = available_moves_maker(board)

    if is_maximizing_player:
        max_eval = -math.inf

        for move in available_moves:
            new_board = list(board)
            new_board[move] = PLAYER_2

            evaluation = minimax(new_board, False, alpha, beta)

            max_eval = max(max_eval, evaluation)
            alpha = max(alpha, max_eval)

            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = math.inf

        for move in available_moves:
            new_board = list(board)
            new_board[move] = PLAYER_1

            evaluation = minimax(new_board, True, alpha, beta)

            min_eval = min(min_eval, evaluation)
            beta = min(beta, min_eval)

            if beta <= alpha:
                break
        return min_eval


def find_best_move(board: list[str]) -> int:
    best_val = -math.inf
    best_move = -1

    available_moves = available_moves_maker(board)

    for move in available_moves:
        new_board = list(board)
        new_board[move] = PLAYER_2

        move_value = minimax(new_board, False, -math.inf, math.inf)

        if move_value > best_val:
            best_val = move_value
            best_move = move

    return best_move

def user_move(board: list[str], player: int) -> tuple[list[str], int]:
    while True:
        try:
            move_str = input(f"{PLAYER_1}'s move (1-9): ")
            move_int = int(move_str)
        except ValueError:
            print("Invalid input. please pick a number between 1 to 9")
            continue

        if not (1 <= move_int <= 9):
            print("Invalid number. please pick a number between 1 to 9")
            continue

        move_index = move_int - 1
        if board[move_index] == EMPTY:
            board[move_index] = PLAYER_1
            player += 1
            return board, player
        else:
            print("This cell is not empty. Pick an empty cell (1-9)\n")


    
def main():
    board = [EMPTY] * 9

    print("Misere Tic-Tac-Toe (Toe-Tac-Tic)")
    print("The player who gets 3 in a row LOSES.")
    print("Player 1 is 'X', Player 2 is 'O'. Moves are entered between 1 to 9.")

    player = 0

    while True:
        print_board(board)

        if player % 2 == 0:
            board, player = user_move(board, player)

        else:
            print("AI thinking...")
            time.sleep(0.5)

            best_move = find_best_move(board)

            if best_move != -1:
                board[best_move] = PLAYER_2
                print(f"AI's move : {best_move + 1}")
                player += 1
            else:
                print("AI could not find a move.")
                break

        if check_three_in_a_row(board, PLAYER_1):
            print_board(board)
            print("Game finished! AI (O) Won!")
            break

        if check_three_in_a_row(board, PLAYER_2):
            print_board(board)
            print("Game finished! Player (X) Won!")
            break

        if check_draw(board):
            print_board(board)
            print("Game finished! DRAW!")
            break

if __name__ == "__main__":
    main()