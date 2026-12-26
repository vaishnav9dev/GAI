import cv2
import numpy as np
import mss


def capture_screen():

    with mss.mss() as screenshot:

        monitor = screenshot.monitors[1]

        captured_image = screenshot.grab(monitor)

        image = np.array(captured_image)

        image = cv2.cvtColor(
            image,
            cv2.COLOR_BGRA2BGR
        )

        return image


def select_game_board(image):

    print("Select the 2048 board.")
    print("Drag a rectangle around the board.")
    print("Press ENTER to confirm.")

    x, y, width, height = cv2.selectROI(
        "Select 2048 Board",
        image,
        showCrosshair=True,
        fromCenter=False
    )

    cv2.destroyWindow("Select 2048 Board")

    if width == 0 or height == 0:
        raise ValueError("No board region selected.")

    board_image = image[
        y:y + height,
        x:x + width
    ]

    return board_image


def process_board(board_image):

    gray = cv2.cvtColor(
        board_image,
        cv2.COLOR_BGR2GRAY
    )

    return gray


def main():

    print("GAI Screen Reader Started")

    image = capture_screen()

    print("Screen captured successfully!")

    board_image = select_game_board(image)

    cv2.imwrite("board_crop.png", board_image)

    print("Board image saved!")

    gray = process_board(board_image)

    cv2.imwrite("board_gray.png", gray)

    print("Grayscale image saved!")

    cv2.imshow("Selected Board", board_image)

    cv2.imshow("Grayscale Board", gray)

    cv2.waitKey(0)

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()