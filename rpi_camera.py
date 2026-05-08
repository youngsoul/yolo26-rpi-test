import cv2
from picamera2 import Picamera2


# Initialize the Picamera2
picam2 = Picamera2()
picam2.preview_configuration.main.size = (600, 400)
picam2.preview_configuration.main.format = "RGB888"
picam2.preview_configuration.align()
picam2.configure("preview")
picam2.start()

while True:
    # Capture frame-by-frame
    frame = picam2.capture_array()

    # Display the resulting frame
    cv2.imshow("Camera", frame)

    # Break the loop if 'q' is pressed
    if cv2.waitKey(1) == ord("q"):
        break

# Release resources and close windows
cv2.destroyAllWindows()