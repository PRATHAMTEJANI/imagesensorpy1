import cv2
import os
import time

cap = cv2.VideoCapture(0)
os.makedirs("shiv_samples", exist_ok=True)

count = 0
print("🛕 Shivling capture mode | Press S to save | Q to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Capture Shivling", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('s'):
        cv2.imwrite(f"shiv_samples/shiv_{count}.jpg", frame)
        print(f"Saved shiv_{count}.jpg")
        count += 1
        time.sleep(0.5)

    if count >= 7 or key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("✅ Calibration images captured")
