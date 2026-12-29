
import cv2
import numpy as np
import mss
import time


# -----------------------------------
# CONFIGURATION
# -----------------------------------

CAPTURE_INTERVAL = 1.0

running = True


# -----------------------------------
# INITIALIZE SCREEN CAPTURE
# -----------------------------------

sct = mss.mss()

monitor = sct.monitors[1]

print("GAI LIVE MONITOR")
print("-------------------------")
print("Capturing your screen...")


# -----------------------------------
# TAKE INITIAL SCREENSHOT
# -----------------------------------

initial_image = np.array(sct.grab(monitor))

initial_image = cv2.cvtColor(
    initial_image,
    cv2.COLOR_BGRA2BGR
)


# -----------------------------------
# SELECT 2048 BOARD REGION
# -----------------------------------

print("Select the complete 2048 board.")

roi = cv2.selectROI(
    "Select 2048 Board",
    initial_image,
    showCrosshair=True,
    fromCenter=False
)

cv2.destroyWindow("Select 2048 Board")

x, y, width, height = roi

if width == 0 or height == 0:
    print("No board selected. Exiting.")
    sct.close()
    raise SystemExit


# Convert selection into screen coordinates

region = {
    "left": monitor["left"] + int(x),
    "top": monitor["top"] + int(y),
    "width": int(width),
    "height": int(height)
}


print("Board region selected!")
print("Starting live monitoring...")


# -----------------------------------
# LIVE MONITORING LOOP
# -----------------------------------

previous_frame = None

last_capture_time = 0

frame_number = 0


try:

    while running:

        current_time = time.monotonic()

        # Capture every second

        if current_time - last_capture_time >= CAPTURE_INTERVAL:

            screenshot = np.array(
                sct.grab(region)
            )

            frame = cv2.cvtColor(
                screenshot,
                cv2.COLOR_BGRA2BGR
            )

            frame_number += 1

            # Detect basic image changes

            if previous_frame is not None:

                difference = cv2.absdiff(
                    previous_frame,
                    frame
                )

                change_score = np.mean(difference)

                if change_score > 2:
                    status = "BOARD IMAGE CHANGED"
                else:
                    status = "BOARD UNCHANGED"

            else:

                change_score = 0
                status = "INITIAL FRAME"

            previous_frame = frame.copy()

            last_capture_time = current_time

            print(
                f"Frame: {frame_number} | "
                f"{status} | "
                f"Difference: {change_score:.2f}"
            )

        # Display latest captured board

        if previous_frame is not None:

            display = previous_frame.copy()

            cv2.putText(
                display,
                "GAI LIVE MONITOR",
                (10, 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            cv2.imshow(
                "GAI - Live 2048 Monitoring",
                display
            )

        # Press Q to stop

        key = cv2.waitKey(30) & 0xFF

        if key == ord("q"):
            running = False


except KeyboardInterrupt:

    print("Monitoring interrupted.")


finally:

    cv2.destroyAllWindows()
    sct.close()

    print("GAI monitoring stopped.")
