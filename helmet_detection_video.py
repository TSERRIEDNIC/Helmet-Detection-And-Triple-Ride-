import cv2
import math
import cvzone
import os
from ultralytics import YOLO

# ✅ Use RTSP stream from IP camera
video_path = "rtsp://admin:yadnik%40123@192.168.1.64:554/Streaming/Channels/101"

cap = cv2.VideoCapture(video_path)

# Load YOLO model with custom weights
model = YOLO("Weights/best.pt")

# Define class names
classNames = ['With Helmet', 'Without Helmet']

# F1 Score metrics
true_positives = 0
false_positives = 0
false_negatives = 0

# Folder for storing violations
violation_folder = "violations"
os.makedirs(violation_folder, exist_ok=True)

frame_count = 0

while True:
    success, img = cap.read()
    if not success:
        print("Unable to read from RTSP stream.")
        break

    results = model(img, stream=True)
    detected_classes = []
    people_on_bike = {}
    helmet_violation = False

    for r in results:
        boxes = r.boxes
        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            w, h = x2 - x1, y2 - y1
            cvzone.cornerRect(img, (x1, y1, w, h))

            conf = math.ceil((box.conf[0] * 100)) / 100
            cls = int(box.cls[0])
            detected_classes.append(cls)

            if cls in [0, 1]:
                bike_id = box.id if hasattr(box, 'id') else 0
                if bike_id not in people_on_bike:
                    people_on_bike[bike_id] = []
                people_on_bike[bike_id].append(cls)

            if cls == 1:
                helmet_violation = True

            if cls == 0:
                true_positives += 1
            else:
                false_positives += 1

            cvzone.putTextRect(img, f'{classNames[cls]} {conf}', (max(0, x1), max(35, y1)), scale=1, thickness=1)

    for bike_id, people in people_on_bike.items():
        if len(people) >= 3 and helmet_violation:
            cvzone.putTextRect(img, f'People on bike: {len(people)}', (10, 60), scale=1, thickness=1)
            frame_path = os.path.join(violation_folder, f"violation_{frame_count}.jpg")
            cv2.imwrite(frame_path, img)
            print(f"Violation detected! Frame saved: {frame_path}")

    frame_count += 1

    expected_classes = [0] * true_positives + [1] * (len(detected_classes) - true_positives)
    for cls in expected_classes:
        if cls == 0 and cls not in detected_classes:
            false_negatives += 1

    precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
    recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0
    f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0

    cvzone.putTextRect(img, f'F1 Score: {f1_score:.2f}', (10, 30), scale=1, thickness=1)
    cv2.imshow("Live Helmet Detection", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
