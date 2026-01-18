import cv2
import numpy as np
import math as m

distance_threshold = 0.06912

# ---------- OPEN LAPTOP CAMERA ----------
frame = cv2.VideoCapture(0)   # built-in laptop camera

if not frame.isOpened():
    print("❌ Laptop camera not accessible")
    exit()

while True:
    ok, img = frame.read()

    # ---------- SAFETY CHECK ----------
    if not ok or img is None:
        print("❌ Failed to read frame from laptop camera")
        break

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    lower_yellow = np.array([20, 100, 100])
    upper_yellow = np.array([30, 255, 255])

    mask = cv2.inRange(hsv, lower_yellow, upper_yellow)
    result = cv2.bitwise_and(img, img, mask=mask)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    le = 65
    XY = []

    for cnt in contours:
        if cv2.contourArea(cnt) > 500:
            text = chr(le)
            le += 1

            x, y, w, h = cv2.boundingRect(cnt)
            cx = x + w // 2
            cy = y + h // 2

            XY.append([cx, cy])

            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
            cv2.circle(img, (cx, cy), 5, (0, 0, 255), -1)
            cv2.putText(img, text, (cx - 20, cy - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 3)

    # ---------- DISTANCE CALCULATION ----------
    for i in range(len(XY) - 1):
        x1, y1 = XY[i]
        x2, y2 = XY[i + 1]

        distance = m.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        real_distance = distance * distance_threshold

        tx = (x1 + x2) // 2
        ty = (y1 + y2) // 2

        cv2.line(img, (x1, y1), (x2, y2), (255, 0, 0), 2)
        cv2.putText(img, f"{real_distance:.2f} cm",
                    (tx, ty),
                    cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 0, 255), 3)

    # ---------- DISPLAY ----------
    cv2.imshow("HSV", hsv)
    cv2.imshow("Mask", mask)
    cv2.imshow("Result", result)
    cv2.imshow("Final Output", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

frame.release()
cv2.destroyAllWindows()
