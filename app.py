import streamlit as st

#Heading
#st.title("GAI")
#Display texr
#st.write("Gaming Artificial Intelligence")
#st.button() creates a button
#st.columns() creates columns
#st.number_input()
#st.number_input() creates a numerical input

import numpy as np

from game_engine import move, get_valid_moves
from ai_engine import (
    recommend_move,
    evaluate_empty_cells,
    evaluate_smoothness,
    evaluate_monotonicity,
    evaluate_corner
)


# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="GAI - Gaming Artificial Intelligence",
    page_icon="",
    layout="wide"
)


# -----------------------------------
# HEADER
# -----------------------------------

st.title("GAI")
st.subheader("Gaming Artificial Intelligence")

st.write(
    "An AI assistant that analyzes your 2048 board "
    "and recommends a strategic move."
)

st.divider()


# -----------------------------------
# BOARD INPUT
# -----------------------------------

st.header("1. Enter your 2048 board")

st.write(
    "Enter the tile values in their current positions. "
    "Use 0 for empty cells."
)

default_board = [
    [2, 4, 8, 16],
    [4, 8, 16, 32],
    [8, 16, 32, 64],
    [0, 0, 0, 0]
]

with st.form("board_form"):

    board_values = []

    for row in range(4):

        columns = st.columns(4)
        current_row = []

        for col in range(4):

            with columns[col]:

                value = st.number_input(
                    f"R{row + 1} C{col + 1}",
                    min_value=0,
                    value=default_board[row][col],
                    step=2,
                    key=f"cell_{row}_{col}"
                )

                current_row.append(value)

        board_values.append(current_row)

    depth = st.select_slider(
        "AI search depth",
        options=[1, 2, 3],
        value=2
    )

    analyze_button = st.form_submit_button(
        "🧠 Analyze Board",
        use_container_width=True
    )


# -----------------------------------
# ANALYSIS
# -----------------------------------

if analyze_button:

    board = np.array(board_values, dtype=int)

    # Validate tile values
    invalid_tiles = [
        int(value)
        for value in board.flatten()
        if value != 0 and (value & (value - 1)) != 0
    ]

    if invalid_tiles:

        st.error(
            "Invalid tile values. Each tile must be 0 "
            "or a power of 2 (2, 4, 8, 16, 32, ...)."
        )

    elif np.count_nonzero(board) == 0:

        st.error("The board cannot be completely empty.")

    else:

        valid_moves = get_valid_moves(board)

        st.divider()
        st.header("2. Board Analysis")

        left, right = st.columns(2)

        with left:

            st.subheader("Current board")
            st.dataframe(
                board,
                hide_index=True,
                use_container_width=True
            )

        with right:

            st.subheader("Board statistics")

            st.metric(
                "Highest tile",
                int(np.max(board))
            )

            st.metric(
                "Empty cells",
                int(evaluate_empty_cells(board))
            )

            st.metric(
                "Available moves",
                len(valid_moves)
            )

        if not valid_moves:

            st.error("Game over! No valid moves remain.")

        else:

            st.divider()
            st.header("3. GAI Recommendation")

            with st.spinner("GAI is thinking..."):

                best_move, expected_score = recommend_move(
                    board,
                    depth=depth
                )

            if best_move is None:

                st.warning("No valid recommendation found.")

            else:

                st.success(
                    f"GAI recommends: {best_move}"
                )

                st.metric(
                    "Expected board evaluation",
                    f"{expected_score:.2f}"
                )

                # Simulate the recommended move
                predicted_board, merge_score, changed = move(
                    board,
                    best_move
                )

                st.subheader(
                    "Board after recommended move"
                )

                st.dataframe(
                    predicted_board,
                    hide_index=True,
                    use_container_width=True
                )

                st.caption(
                    "This is the board immediately after the move, "
                    "before the game generates its next random tile."
                )

                st.write(
                    f"Immediate merge score: {merge_score}"
                )

                st.divider()
                st.header("4. Why did GAI choose this?")

                metric1, metric2 = st.columns(2)

                with metric1:

                    st.write("**Current board**")

                    st.write(
                        "Empty cells:",
                        int(evaluate_empty_cells(board))
                    )

                    st.write(
                        "Smoothness:",
                        round(evaluate_smoothness(board), 2)
                    )

                    st.write(
                        "Monotonicity:",
                        round(evaluate_monotonicity(board), 2)
                    )

                    st.write(
                        "Corner bonus:",
                        round(evaluate_corner(board), 2)
                    )

                with metric2:

                    st.write("**After recommended move**")

                    st.write(
                        "Empty cells:",
                        int(evaluate_empty_cells(predicted_board))
                    )

                    st.write(
                        "Smoothness:",
                        round(
                            evaluate_smoothness(predicted_board),
                            2
                        )
                    )

                    st.write(
                        "Monotonicity:",
                        round(
                            evaluate_monotonicity(predicted_board),
                            2
                        )
                    )

                    st.write(
                        "Corner bonus:",
                        round(evaluate_corner(predicted_board), 2)
                    )

                st.info(
                    "GAI compares possible moves and their possible "
                    "random tile outcomes using Expectimax. "
                    "It selects the move with the highest expected "
                    "heuristic evaluation."
                )

st.divider()

st.caption(
    "GAI | Gaming Artificial Intelligence | MVP"
)



