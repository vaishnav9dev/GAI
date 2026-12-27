import numpy as np

from game_engine import (
    move,
    get_valid_moves
)

def evaluate_empty_cells(board):
    return np.count_nonzero(board == 0)

def evaluate_smoothness(board):

    log_board = np.zeros((4, 4), dtype=float)

    nonzero = board > 0
    log_board[nonzero] = np.log2(board[nonzero])

    score = 0

    for row in range(4):
        for col in range(4):

            if board[row, col] == 0:
                continue

            if col < 3 and board[row, col + 1] != 0:
                difference = abs(
                    log_board[row, col] -
                    log_board[row, col + 1]
                )
                score -= difference

            if row < 3 and board[row + 1, col] != 0:
                difference = abs(
                    log_board[row, col] -
                    log_board[row + 1, col]
                )
                score -= difference

    return score

def evaluate_monotonicity(board):

    log_board = np.zeros((4, 4), dtype=float)

    nonzero = board > 0
    log_board[nonzero] = np.log2(board[nonzero])

    totals = [0, 0, 0, 0]

    for row in range(4):

        for col in range(3):

            current = log_board[row, col]
            next_value = log_board[row, col + 1]

            if current > 0 and next_value > 0:

                difference = next_value - current

                if difference > 0:
                    totals[0] -= difference
                else:
                    totals[1] += difference

    for col in range(4):

        for row in range(3):

            current = log_board[row, col]
            next_value = log_board[row + 1, col]

            if current > 0 and next_value > 0:

                difference = next_value - current

                if difference > 0:
                    totals[2] -= difference
                else:
                    totals[3] += difference

    return max(totals[0], totals[1]) + max(totals[2], totals[3])


def evaluate_corner(board):

    largest_tile = np.max(board)

    corners = [
        board[0, 0],
        board[0, 3],
        board[3, 0],
        board[3, 3]
    ]

    if largest_tile in corners:
        return np.log2(largest_tile)

    return 0

def evaluate_board(board):

    empty_score = evaluate_empty_cells(board)
    smoothness_score = evaluate_smoothness(board)
    monotonicity_score = evaluate_monotonicity(board)
    corner_score = evaluate_corner(board)

    return (
        270 * empty_score
        + 12 * smoothness_score
        + 18 * monotonicity_score
        + 10 * corner_score
    )

def player_node(board, depth):

    valid_moves = get_valid_moves(board)

    if depth == 0 or not valid_moves:
        return evaluate_board(board)

    best_score = float("-inf")

    for direction in valid_moves:

        new_board, score, changed = move(board, direction)

        if not changed:
            continue

        value = chance_node(new_board, depth - 1)

        best_score = max(best_score, value)

    return best_score

def chance_node(board, depth):

    empty_positions = np.argwhere(board == 0)

    if depth == 0 or len(empty_positions) == 0:
        return evaluate_board(board)

    expected_value = 0

    position_probability = 1 / len(empty_positions)

    for row, col in empty_positions:

        board_with_2 = board.copy()
        board_with_2[row, col] = 2

        board_with_4 = board.copy()
        board_with_4[row, col] = 4

        value_2 = player_node(board_with_2, depth)

        value_4 = player_node(board_with_4, depth)

        expected_value += position_probability * (
            0.9 * value_2 + 0.1 * value_4
        )

    return expected_value

def recommend_move(board, depth=2):

    valid_moves = get_valid_moves(board)

    if not valid_moves:
        return None, None

    best_move = None
    best_score = float("-inf")

    for direction in valid_moves:

        new_board, score, changed = move(board, direction)

        if not changed:
            continue

        expected_score = chance_node(new_board, depth - 1)

        if expected_score > best_score:
            best_score = expected_score
            best_move = direction

    return best_move, best_score

def main():

    board = np.array([
        [2, 4, 8, 16],
        [4, 8, 16, 32],
        [8, 16, 32, 64],
        [0, 0, 0, 0]
    ])

    print("CURRENT BOARD:")
    print(board)

    print("\nBOARD EVALUATION:")
    print(evaluate_board(board))

    print("\nRECOMMENDING MOVE...")

    direction, score = recommend_move(board, depth=2)

    print("Recommended direction:", direction)
    print("Expected evaluation:", score)


if __name__ == "__main__":
    main()