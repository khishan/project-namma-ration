import cv2
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolov8n.pt")

# Open webcam (try 0, if not working try 1)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    # Run YOLO detection
    results = model(frame)

    people_count = 0

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            if cls == 0:  # Class 0 = person
                people_count += 1

    # Decide crowd status
    if people_count <= 10python detector.py:
        status = "GREEN"
        color = (0, 255, 0)  # Green
    elif people_count <= 30:
        status = "YELLOW"
        color = (0, 255, 255)  # Yellow
    else:
        status = "RED"
        color = (0, 0, 255)  # Red

    # Display text on video
    cv2.putText(frame, f"People Count: {people_count}",
                (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                1, color, 2)

    cv2.putText(frame, f"Status: {status}",
                (20, 80), cv2.FONT_HERSHEY_SIMPLEX,
                1, color, 2)

    # Show video window
    cv2.imshow("CCTV Crowd Detection", frame)

    # Safer exit key (ESC)
    key = cv2.waitKey(1)
    if key == 27:  # ESC key
        break

# Release everything properly
cap.release()
cv2.destroyAllWindows()