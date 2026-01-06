import streamlit as st
import cv2
from src.pose_detector import PoseDetector
from src.exercise_analyzer import ExerciseAnalyzer

st.set_page_config(page_title="PoseMaster AI Coach", layout="wide")
st.title("🏋️ PoseMaster – AI Fitness Coach")

exercise = st.selectbox("Choose Exercise", ["squat", "pushup", "lunge"])

run = st.checkbox("Start Camera")

FRAME = st.image([])

pose = PoseDetector()
analyzer = ExerciseAnalyzer()
cap = cv2.VideoCapture(0)

if run:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        frame, lm = pose.detect(frame)

        if lm:
            getattr(analyzer, exercise)(lm)

            cv2.putText(frame, f"Reps: {analyzer.reps[exercise]}",
                        (20,40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

            if analyzer.feedback:
                st.info(analyzer.feedback)

        FRAME.image(frame, channels="BGR")

cap.release()
