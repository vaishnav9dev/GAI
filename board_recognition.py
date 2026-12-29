
import cv2
import numpy as np
import pytesseract
import re


# If Tesseract is not in your Windows PATH, uncomment this
# and change the path if you installed it somewhere else.
#
# pytesseract.pytesseract.tesseract_cmd = (
#     r"C:\Program Files\Tesseract-OCR\tesseract.exe"
# )


# Tile centers measured from your screenshot.
# These are proportions, so they scale with the image size.
X_CENTERS = [0.145, 0.388, 0.631, 0.876]
Y_CENTERS = [0.150, 0.385, 0.621, 0.862]

# Size of the central region used for OCR.
CELL_HALF_WIDTH = 0.075
CELL_HALF_HEIGHT = 0.070

VALID_TILES = {2 ** n for n in range(1, 17)}


def read_tile(image, center_x, center_y):
    """
    Read one tile from the board image.

    Returns:
        tile_value: integer or None
        confidence: OCR confidence
    """

    height, width = image.shape[:2]

    # Convert normalized center coordinates to pixels.
    cx = int(center_x * width)
    cy = int(center_y * height)

    half_w = int(CELL_HALF_WIDTH * width)
    half_h = int(CELL_HALF_HEIGHT * height)

    # Crop the central part of the tile.
    x1 = max(0, cx - half_w)
    x2 = min(width, cx + half_w)
    y1 = max(0, cy - half_h)
    y2 = min(height, cy + half_h)

    tile = image[y1:y2, x1:x2]

    if tile.size == 0:
        return None, 0

    # Convert to grayscale and enlarge for OCR.
    gray = cv2.cvtColor(tile, cv2.COLOR_BGR2GRAY)
    enlarged = cv2.resize(
        gray,
        None,
        fx=3,
        fy=3,
        interpolation=cv2.INTER_CUBIC
    )

    # Try both normal and inverted thresholding.
    # This helps with white numbers and dark numbers.
    _, normal = cv2.threshold(
        enlarged, 0, 255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    inverted = cv2.bitwise_not(normal)

    config = (
        "--psm 8 "
        "-c tessedit_char_whitelist=0123456789"
    )

    candidates = []

    for processed in [normal, inverted]:

        data = pytesseract.image_to_data(
            processed,
            config=config,
            output_type=pytesseract.Output.DICT
        )

        for text, confidence in zip(
            data["text"],
            data["conf"]
        ):
            text = text.strip()

            try:
                confidence = float(confidence)
            except ValueError:
                continue

            if not text.isdigit():
                continue

            value = int(text)

            if value in VALID_TILES:
                candidates.append((value, confidence))

    if not candidates:
        return None, 0

    # Return the candidate with the highest OCR confidence.
    candidates.sort(key=lambda item: item[1], reverse=True)

    return candidates[0]


def recognize_board(image):
    """
    Convert a complete 2048 board screenshot
    into a 4x4 NumPy matrix.
    """

    if image is None:
        raise ValueError("Could not read the board image.")

    board = np.zeros((4, 4), dtype=int)
    confidence_matrix = np.zeros((4, 4), dtype=float)

    for row in range(4):
        for col in range(4):

            value, confidence = read_tile(
                image,
                X_CENTERS[col],
                Y_CENTERS[row]
            )

            if value is not None:
                board[row, col] = value
                confidence_matrix[row, col] = confidence

    return board, confidence_matrix


def validate_board(board):
    """
    Check whether the recognized board is structurally valid.
    """

    if board.shape != (4, 4):
        return False

    for value in board.flatten():
        if value != 0 and value not in VALID_TILES:
            return False

    return True


def main():

    image = cv2.imread("test_board.png")

    if image is None:
        print("ERROR: test_board.png not found.")
        print("Put the screenshot in your GAI project folder.")
        return

    try:
        board, confidence = recognize_board(image)

    except pytesseract.TesseractNotFoundError:
        print("ERROR: Tesseract OCR was not found.")
        print("Install Tesseract OCR or configure its executable path.")
        return

    print("\nGAI BOARD RECOGNITION")
    print("-------------------------")

    print("\nRecognized board:")
    print(board)

    print("\nOCR confidence:")
    print(np.round(confidence, 1))

    if validate_board(board):
        print("\nBoard structure: VALID")
    else:
        print("\nBoard structure: INVALID")

    print("\nEmpty cells:", np.count_nonzero(board == 0))
    print("Maximum tile:", np.max(board))


if __name__ == "__main__":
    main()
