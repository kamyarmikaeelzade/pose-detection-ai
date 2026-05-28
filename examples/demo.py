import cv2
import sys
sys.path.append('..')
from src.pose_detector import PoseDetector
from src.posture_analyzer import PostureAnalyzer
from src.movement_tracker import MovementTracker
from src.visualizer import Visualizer

def main():
    cap = cv2.VideoCapture(0)
    detector = PoseDetector()
    analyzer = PostureAnalyzer()
    tracker = MovementTracker()
    viz = Visualizer()

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        detector.detect(frame)
        frame = detector.draw_landmarks(frame)
        landmarks = detector.get_landmarks(frame)

        angles = analyzer.analyze(landmarks)
        tracker.update(landmarks)
        frame = viz.draw_angles(frame, landmarks, angles)

        cv2.imshow('Pose Detection', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    main()

