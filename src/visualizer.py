import cv2

class Visualizer:
    @staticmethod
    def draw_angles(frame, landmarks, angles):
        for joint, angle in angles.items():
            import mediapipe as mp
            POSE = mp.solutions.pose.PoseLandmark
            joint_map = {
                'left_elbow': POSE.LEFT_ELBOW.value,
                'right_elbow': POSE.RIGHT_ELBOW.value,
                'left_knee': POSE.LEFT_KNEE.value,
                'right_knee': POSE.RIGHT_KNEE.value,
            }
            idx = joint_map.get(joint)
            if idx and idx in landmarks:
                x, y = landmarks[idx]
                cv2.putText(frame, f"{angle:.1f}°", (x, y),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
        return frame
