import numpy as np


class RealTimeEvaluator:
    """
    Real-time evaluation of joint angles during exercise.

    It compares the current joint angle with an ideal (reference)
    angle and tracks error statistics over time.
    """

    def __init__(self):
        self.errors = []

    def evaluate(self, current_angle: float, target_angle: float):
        """
        Evaluate the current angle against a target angle.

        Args:
            current_angle (float): angle measured from pose
            target_angle (float): ideal biomechanical angle

        Returns:
            dict: evaluation metrics and form quality
        """
        error = abs(current_angle - target_angle)
        self.errors.append(error)

        mean_error = float(np.mean(self.errors))
        max_error = float(np.max(self.errors))

        # Form quality thresholds (degrees)
        if error <= 10:
            quality = "Good Form"
        elif error <= 20:
            quality = "Adjust Slightly"
        else:
            quality = "Poor Form"

        return {
            "current_angle": round(current_angle, 2),
            "target_angle": target_angle,
            "current_error": round(error, 2),
            "mean_error": round(mean_error, 2),
            "max_error": round(max_error, 2),
            "quality": quality,
        }
if __name__ == "__main__":
    evaluator = RealTimeEvaluator()

    print("Evaluation Demo")
    print("----------------")

    for angle in [92, 98, 105, 87, 100]:
        result = evaluator.evaluate(angle, 100)
        print(result)