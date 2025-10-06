import cv2
import math
import cvzone
import os
import json
from datetime import datetime
from ultralytics import YOLO

# ------------------- Paths and Folders -------------------
video_path = "Media/bikes.mp4"               # Your input video
violation_folder = "violations"              # Folder to save violation images
VIOLATIONS_JSON = os.path.join(violation_folder, "violations.json")  # JSON file

os.makedirs(violation_folder, exist_ok=True)

# ------------------- Load YOLO Model -------------------
model = YOLO("Weights/best.pt")
classNames = ['With Helmet', 'Without Helmet']

# ------------------- Metrics for F1 Score -------------------
true_positives = 0
false_positives = 0
false_negatives = 0

# ------------------- Save violation function -------------------
def save_violation(vehicle_number, violation_type, image_file):
    # Load existing violations or create new
    if os.path.exists(VIOLATIONS_JSON):
        with open(VIOLATIONS_JSON, 'r') as f:
            violations = json.load(f)
    else:
        violations = []

    # Create new violation entry
    new_violation = {
        "id": len(violations) + 1,
        "vehicle_number": vehicle_number,
        "type": violation_type,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "image": image_file
    }

    # Append and save
    violations.append(new_violation)
    with open(VIOLATIONS_JSON, 'w') as f:
        json.dump(violations, f, indent=4)

# ------------------- Video Capture -------------------
cap = cv2.VideoCapture(video_path)
frame_count = 0

while True:
    success, img = cap.read()
    if not success:
        break

    results = model(img, stream=True)
    detected_classes = []
    people_on_bike = {}
    helmet_violation = False

    # ------------------- Detection Loop -------------------
    for r in results:
        boxes = r.boxes
        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            w, h = x2 - x1, y2 - y1
            conf = math.ceil((box.conf[0] * 100)) / 100
            cls = int(box.cls[0])

            # Draw bounding box
            cvzone.cornerRect(img, (x1, y1, w, h))
            cvzone.putTextRect(img, f'{classNames[cls]} {conf}', (max(0, x1), max(35, y1)), scale=1, thickness=1)

            # Track detected classes
            detected_classes.append(cls)

            # Count people on bike
            if cls in [0, 1]:
                bike_id = getattr(box, "id", 0)
                if bike_id not in people_on_bike:
                    people_on_bike[bike_id] = []
                people_on_bike[bike_id].append(cls)

            # Violation check
            if cls == 1:
                helmet_violation = True

            # Metrics
            if cls == 0:
                true_positives += 1
            else:
                false_positives += 1

    # ------------------- Check Violations and Save -------------------
    for bike_id, people in people_on_bike.items():
        violation_type = []

        # Triple ride
        if len(people) >= 3:
            violation_type.append("Triple Ride")

        # Without Helmet
        if 1 in people:
            violation_type.append("Without Helmet")

        if violation_type:
            # Save frame
            frame_name = f"violation_{frame_count}.jpg"
            frame_path = os.path.join(violation_folder, frame_name)
            cv2.imwrite(frame_path, img)
            print("Violation detected for:", f"Bike_{bike_id}", violation_type)
            print(f"Frame saved: {frame_path}")

            # Save violation to JSON
            vehicle_number = f"Bike_{bike_id}"  # placeholder
            save_violation(vehicle_number, " & ".join(violation_type), frame_name)

    frame_count += 1

    # ------------------- Calculate False Negatives -------------------
    expected_classes = [0] * true_positives + [1] * (len(detected_classes) - true_positives)
    for cls in expected_classes:
        if cls == 0 and cls not in detected_classes:
            false_negatives += 1

    # ------------------- F1 Score -------------------
    precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
    recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0
    f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    cvzone.putTextRect(img, f'F1 Score: {f1_score:.2f}', (10, 30), scale=1, thickness=1)

    # Show live video
    cv2.imshow("Helmet Detection", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ------------------- Release -------------------
cap.release()
cv2.destroyAllWindows()
