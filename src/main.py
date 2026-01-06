import cv2
from src.pose_detector import PoseDetector
from src.exercise_analyzer import ExerciseAnalyzer
from src.coco_utils import load_coco, get_person_images

# Load COCO just to validate dataset presence
coco = load_coco()
img_ids = get_person_images(coco, limit=5)
print(f"COCO loaded successfully with {len(img_ids)} person samples")

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Camera not accessible. Check macOS camera permissions.")
    exit(1)

pose = PoseDetector()
analyzer = ExerciseAnalyzer()

exercise = input("Choose exercise (squat / pushup / lunge): ").lower()

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    frame, landmarks = pose.detect(frame)

    if landmarks:
        if exercise == "squat":
            analyzer.squat(landmarks)
        elif exercise == "pushup":
            analyzer.pushup(landmarks)
        else:
            analyzer.lunge(landmarks)

        cv2.putText(
            frame,
            f"Reps: {analyzer.reps[exercise]}",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        if analyzer.feedback:
            cv2.putText(
                frame,
                analyzer.feedback[:70],
                (30, 90),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 0),
                2
            )

    cv2.imshow("PoseMaster – COCO Based AI Coach", frame)

    if cv2.waitKey(10) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
