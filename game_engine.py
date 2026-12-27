import numpy as np


# 1. Remove empty spaces from a row
def compress(row):

    new_row = []

    for value in row:

        if value != 0:
            new_row.append(int(value))

    while len(new_row) < 4:
        new_row.append(0)

    return new_row


# 2. Merge equal adjacent tiles
def merge(row):

    new_row = []
    score = 0

    i = 0

    while i < len(row):

        if i + 1 < len(row) and row[i] == row[i + 1]:

            merged_value = row[i] * 2

            new_row.append(merged_value)

            score += merged_value

            i += 2

        else:

            new_row.append(row[i])

            i += 1

    while len(new_row) < 4:
        new_row.append(0)

    return new_row, score


# 3. Move one row towards LEFT
def move_left_row(row):

    row = compress(row)

    row, score = merge(row)

    row = compress(row)

    return row, score


# 4. Move one row towards RIGHT
def move_right_row(row):

    reversed_row = row[::-1]

    moved_row, score = move_left_row(reversed_row)

    return moved_row[::-1], score


# 5. Display the board
def display_board(board):

    print("\n---------------------")

    for row in board:

        for value in row:
            print(f"{value:5}", end="")

        print()

    print("---------------------")


# 6. Simulate a movement
def move(board, direction):

    original = np.array(board, dtype=int, copy=True)

    if original.shape != (4, 4):
        raise ValueError("Board must be 4x4")

    if np.any(original < 0):
        raise ValueError("Tile values cannot be negative")

    if np.any((original != 0) & ((original & (original - 1)) != 0)):
        raise ValueError("Non-zero tile values must be powers of two")

    new_board = original.copy()

    total_score = 0

    if direction == "LEFT":

        for i in range(4):

            row, score = move_left_row(new_board[i])

            new_board[i] = row

            total_score += score

    elif direction == "RIGHT":

        for i in range(4):

            row, score = move_right_row(new_board[i])

            new_board[i] = row

            total_score += score

    elif direction == "UP":

        transposed = new_board.T.copy()

        for i in range(4):

            row, score = move_left_row(transposed[i])

            transposed[i] = row

            total_score += score

        new_board = transposed.T.copy()

    elif direction == "DOWN":

        transposed = new_board.T.copy()

        for i in range(4):

            row, score = move_right_row(transposed[i])

            transposed[i] = row

            total_score += score

        new_board = transposed.T.copy()

    else:

        raise ValueError("Invalid direction")

    changed = not np.array_equal(original, new_board)

    return new_board, total_score, changed


# 7. Generate a random tile
def add_random_tile(board, rng=None):

    new_board = np.array(board, dtype=int, copy=True)

    empty_positions = np.argwhere(new_board == 0)

    if len(empty_positions) == 0:
        return new_board

    if rng is None:
        rng = np.random.default_rng()

    position = rng.integers(len(empty_positions))

    row, col = empty_positions[position]

    value = rng.choice([2, 4], p=[0.9, 0.1])

    new_board[row, col] = value

    return new_board


# 8. Find valid moves
def get_valid_moves(board):

    directions = ["UP", "DOWN", "LEFT", "RIGHT"]

    valid_moves = []

    for direction in directions:

        _, _, changed = move(board, direction)

        if changed:
            valid_moves.append(direction)

    return valid_moves


# 9. Check whether the game is over
def is_game_over(board):

    return len(get_valid_moves(board)) == 0


# 10. Run a test
def main():

    board = np.array([
        [2, 2, 4, 0],
        [0, 4, 4, 0],
        [2, 0, 0, 2],
        [0, 0, 0, 0]
    ])

    print("INITIAL BOARD")

    display_board(board)

    directions = ["UP", "DOWN", "LEFT", "RIGHT"]

    for direction in directions:

        new_board, score, changed = move(board, direction)

        print("\nMOVE:", direction)

        display_board(new_board)

        print("Score gained:", score)

        print("Board changed:", changed)

    print("\nVALID MOVES:", get_valid_moves(board))

    print("GAME OVER:", is_game_over(board))


if __name__ == "__main__":
    main()