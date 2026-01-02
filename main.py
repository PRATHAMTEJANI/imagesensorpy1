import cv2
import numpy as np
import os
from playsound import playsound
import threading

# ---------- LOAD PERSONAL SHIVLING SAMPLES ----------
samples = []
for file in os.listdir("shiv_samples"):
    img = cv2.imread(os.path.join("shiv_samples", file))
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    samples.append(hsv)

# ---------- AUTO HSV RANGE FROM YOUR SHIVLING ----------
hsv_stack = np.concatenate([s.reshape(-1,3) for s in samples])
lower = np.percentile(hsv_stack, 5, axis=0)
upper = np.percentile(hsv_stack, 95, axis=0)

print("🎯 HSV RANGE LEARNED FROM YOUR SHIVLING")
print("LOWER:", lower)
print("UPPER:", upper)

cap = cv2.VideoCapture(0)
played = False

print("🛕 Personal Shivling Detection Active")

def play_chalisa():
    playsound("hanuman_chalisa.mp3")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, lower, upper)

    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    detected = False

    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 4000:  # ignore small noise
            x, y, w, h = cv2.boundingRect(cnt)
            aspect = h / float(w)

            # Shivling shape filter
            if 1.2 < aspect < 2.8:
                detected = True
                cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)
                cv2.putText(frame, "MY SHIVLING",
                            (x, y-10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8, (0,255,0), 2)

    if detected and not played:
        print("🕉️ MY SHIVLING DETECTED → Hanuman Chalisa Playing")
        played = True
        threading.Thread(target=play_chalisa).start()

    if not detected:
        played = False

    cv2.imshow("Personal Shivling Detector", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
