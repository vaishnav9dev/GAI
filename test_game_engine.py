import numpy as np

from game_engine import (
    move,
    get_valid_moves,
    is_game_over,
    add_random_tile
)


# TEST 1: Two equal tiles merge
board = np.array([
    [2, 2, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
])

result, score, changed = move(board, "LEFT")

assert np.array_equal(
    result[0],
    [4, 0, 0, 0]
)

assert score == 4
assert changed is True

print("TEST 1 PASSED")


# TEST 2: Tiles must not merge twice
board = np.array([
    [2, 2, 4, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
])

result, score, changed = move(board, "LEFT")

assert np.array_equal(
    result[0],
    [4, 4, 0, 0]
)

print("TEST 2 PASSED")


# TEST 3: RIGHT movement
board = np.array([
    [2, 0, 2, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
])

result, score, changed = move(board, "RIGHT")

assert np.array_equal(
    result[0],
    [0, 0, 0, 4]
)

print("TEST 3 PASSED")


# TEST 4: Original board must remain unchanged
board = np.array([
    [2, 2, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
])

original = board.copy()

move(board, "LEFT")

assert np.array_equal(board, original)

print("TEST 4 PASSED")


# TEST 5: Random tile generation
rng = np.random.default_rng(42)

board = np.zeros((4, 4), dtype=int)

result = add_random_tile(board, rng)

assert np.count_nonzero(result) == 1

print("TEST 5 PASSED")


# TEST 6: Game over detection
board = np.array([
    [2, 4, 2, 4],
    [4, 2, 4, 2],
    [2, 4, 2, 4],
    [4, 2, 4, 2]
])

assert is_game_over(board) is True

print("TEST 6 PASSED")

# TEST 7: UP movement
board = np.array([
    [2, 0, 0, 0],
    [0, 2, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
])

up_board, score, changed = move(board, "UP")

assert np.array_equal(
    up_board[0, :],
    [2, 2, 0, 0]
)

assert changed is True
print("TEST 7 PASSED")


# TEST 8: DOWN movement
down_board, score, changed = move(board, "DOWN")

assert np.array_equal(
    down_board[3, :],
    [2, 2, 0, 0]
)

assert changed is True
print("TEST 8 PASSED")