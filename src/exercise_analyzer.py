import mediapipe as mp
from src.utils import calculate_angle
from src.ai_coach import AICoach
from src.voice_feedback import VoiceFeedback
from src.evaluation import RealTimeEvaluator

# Safe MediaPipe landmark reference
PoseLandmark = mp.solutions.pose.PoseLandmark


class ExerciseAnalyzer:
    # Reference biomechanical angles (degrees)
    REFERENCE_ANGLES = {
        "squat": 100,    # knee angle
        "pushup": 90,    # elbow angle
        "lunge": 95      # knee angle
    }

    def __init__(self):
        self.ai = AICoach()
        self.voice = VoiceFeedback(cooldown=5)
        self.evaluator = RealTimeEvaluator()

        self.feedback = ""
        self.reps = {"squat": 0, "pushup": 0, "lunge": 0}
        self.state = {"squat": "up", "pushup": "up", "lunge": "up"}

    # ---------------- SQUAT ---------------- #
    def squat(self, lm):
        hip = lm[PoseLandmark.LEFT_HIP]
        knee = lm[PoseLandmark.LEFT_KNEE]
        ankle = lm[PoseLandmark.LEFT_ANKLE]

        angle = calculate_angle(hip, knee, ankle)

        # Rep counting
        if angle > 160:
            self.state["squat"] = "up"
        if angle < 90 and self.state["squat"] == "up":
            self.state["squat"] = "down"
            self.reps["squat"] += 1

        # Real-time evaluation
        eval_result = self.evaluator.evaluate(
            current_angle=angle,
            target_angle=self.REFERENCE_ANGLES["squat"]
        )

        self.feedback = (
            f"{eval_result['quality']} | "
            f"Error: {eval_result['current_error']:.1f}°"
        )

        # Voice feedback only if form is not good
        if eval_result["quality"] != "Good Form":
            self.voice.speak(self.feedback)

    # ---------------- PUSHUP ---------------- #
    def pushup(self, lm):
        shoulder = lm[PoseLandmark.LEFT_SHOULDER]
        elbow = lm[PoseLandmark.LEFT_ELBOW]
        wrist = lm[PoseLandmark.LEFT_WRIST]

        angle = calculate_angle(shoulder, elbow, wrist)

        if angle > 160:
            self.state["pushup"] = "up"
        if angle < 90 and self.state["pushup"] == "up":
            self.state["pushup"] = "down"
            self.reps["pushup"] += 1

        eval_result = self.evaluator.evaluate(
            current_angle=angle,
            target_angle=self.REFERENCE_ANGLES["pushup"]
        )

        self.feedback = (
            f"{eval_result['quality']} | "
            f"Error: {eval_result['current_error']:.1f}°"
        )

        if eval_result["quality"] != "Good Form":
            self.voice.speak(self.feedback)

    # ---------------- LUNGE ---------------- #
    def lunge(self, lm):
        hip = lm[PoseLandmark.LEFT_HIP]
        knee = lm[PoseLandmark.LEFT_KNEE]
        ankle = lm[PoseLandmark.LEFT_ANKLE]

        angle = calculate_angle(hip, knee, ankle)

        if angle > 160:
            self.state["lunge"] = "up"
        if angle < 90 and self.state["lunge"] == "up":
            self.state["lunge"] = "down"
            self.reps["lunge"] += 1

        eval_result = self.evaluator.evaluate(
            current_angle=angle,
            target_angle=self.REFERENCE_ANGLES["lunge"]
        )

        self.feedback = (
            f"{eval_result['quality']} | "
            f"Error: {eval_result['current_error']:.1f}°"
        )

        if eval_result["quality"] != "Good Form":
            self.voice.speak(self.feedback)
