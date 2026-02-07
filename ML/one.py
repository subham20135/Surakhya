from ultralytics import YOLO
import cv2
import time

# Load your trained weapon detection model
model = YOLO("best.pt")   # make sure this file exists

# Open webcam
cap = cv2.VideoCapture(0)
#open phone webcam
#url = "http://192.168.29.62:8080/video"
#cap = cv2.VideoCapture(url)

# Optional performance tuning
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_FPS, 15)

if not cap.isOpened():
    print("❌ Could not open webcam")
    exit()

prev_time = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # ---------- FPS ----------
    curr_time = time.time()
    fps = 1 / (curr_time - prev_time) if prev_time != 0 else 0
    prev_time = curr_time

    # ---------- WEAPON DETECTION ----------
    results = model(
        frame,
        conf=0.61,
        imgsz=640,
        verbose=False
    )

    for r in results:
        for box, conf in zip(r.boxes.xyxy, r.boxes.conf):
            x1, y1, x2, y2 = map(int, box)
            confidence = float(conf)

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
            cv2.putText(
                frame,
                f"Weapon {confidence:.2f}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 255),
                2
            )

    # ---------- DISPLAY FPS ----------
    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 0),
        2
    )

    cv2.imshow("Weapon Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()