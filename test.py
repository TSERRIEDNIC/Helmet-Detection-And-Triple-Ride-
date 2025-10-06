import cv2
import cvzone
from ultralytics import YOLO

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# RTSP stream URL (with encoded '@')
url = "rtsp://admin:yadnik%40123@192.168.1.64:554/Streaming/Channels/101"

# Open the stream
cap = cv2.VideoCapture(url)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to read from stream")
        break

    # Run detection
    results = model(frame, stream=True)

    # Process results
    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])
            if cls == 0:  # class 0 = 'person' in COCO
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                w, h = x2 - x1, y2 - y1

                # Draw bounding box and label
                cvzone.cornerRect(frame, (x1, y1, w, h), l=9)
                cvzone.putTextRect(frame, f'Person {conf:.2f}', (x1, y1 - 10), scale=1, thickness=1)

    # Show result
    cv2.imshow("Person Detection - RTSP", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
