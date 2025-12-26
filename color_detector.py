import cv2
import numpy as np
colors = {
    "Red": (255, 0, 0),
    "Green": (0, 255, 0),
    "Blue": (0, 0, 255),
    "Yellow": (255, 255, 0),
    "Cyan": (0, 255, 255),
    "Magenta": (255, 0, 255),
    "White": (255, 255, 255),
    "Black": (0, 0, 0),
    "Orange": (255, 165, 0),
    "Purple": (128, 0, 128)
}
def get_closest_color_name(r, g, b):
    min_dist = float('inf')
    color_name = ""
    for name, (cr, cg, cb) in colors.items():
        dist = ((r-cr)**2 + (g-cg)**2 + (b-cb)**2) ** 0.5
        if dist < min_dist:
            min_dist = dist
            color_name = name
    return color_name
cap = cv2.VideoCapture(0)  
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    height, width, _ = frame.shape
    cx, cy = width // 2, height // 2
    size = 50
    roi = frame[cy-size:cy+size, cx-size:cx+size]

    avg_color = roi.mean(axis=0).mean(axis=0)
    b, g, r = int(avg_color[0]), int(avg_color[1]), int(avg_color[2])

    color_name = get_closest_color_name(r, g, b)

    cv2.rectangle(frame, (cx-size, cy-size), (cx+size, cy+size), (255,255,255), 2)
    cv2.putText(frame, f"{color_name} ({r},{g},{b})", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
    cv2.rectangle(frame, (10, 50), (150, 100), (b, g, r), -1)

    cv2.imshow("Real-Time Color Detector", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

