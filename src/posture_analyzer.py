from .angle_calculator import AngleCalculator
import mediapipe as mp

POSE = mp.solutions.pose.PoseLandmark

class PostureAnalyzer:
    def __init__(self):
        self.calc = AngleCalculator()

    def analyze(self, landmarks):
        results = {}
        try:
            results['left_elbow'] = self.calc.calculate(
                landmarks[POSE.LEFT_SHOULDER.value],
                landmarks[POSE.LEFT_ELBOW.value],
                landmarks[POSE.LEFT_WRIST.value]
            )
            results['right_elbow'] = self.calc.calculate(
                landmarks[POSE.RIGHT_SHOULDER.value],
                landmarks[POSE.RIGHT_ELBOW.value],
                landmarks[POSE.RIGHT_WRIST.value]
            )
            results['left_knee'] = self.calc.calculate(
                landmarks[POSE.LEFT_HIP.value],
                landmarks[POSE.LEFT_KNEE.value],
                landmarks[POSE.LEFT_ANKLE.value]
            )
            results['right_knee'] = self.calc.calculate(
                landmarks[POSE.RIGHT_HIP.value],
                landmarks[POSE.RIGHT_KNEE.value],
                landmarks[POSE.RIGHT_ANKLE.value]
            )except KeyError:
            pass
        return results
