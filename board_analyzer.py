import numpy as np

def board_analyze(board):

    empty_cells=np.count_nonzero(board==0)

    highest_tile=np.max(board)

    total_value=np.sum(board)

    return empty_cells,highest_tile,total_value

def display_board(board):

    print("\nCurrent 2048 board")

    for row in board:
        for value in row:
            print(value," ",end="")
        print()

def main():

    board=np.array([
        [2,0,4,0],
        [0,2,0,0],
        [0,0,4,0],
        [0,0,0,2]
    ])

    display_board(board)

    empty,highest,total=board_analyze(board)
    print("BOard_analysis")
    print("Empty cells", empty)
    print("Highest value", highest)
    print("Total value",total)


if __name__=="__main__":
    main()