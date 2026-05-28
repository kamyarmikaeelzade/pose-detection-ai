class MovementTracker:
    def __init__(self, history_size=30):
        self.history = []
        self.history_size = history_size

    def update(self, landmarks):
        self.history.append(landmarks)
        if len(self.history) > self.history_size:
            self.history.pop(0)

    def get_displacement(self, landmark_idx):
        if len(self.history) < 2:
            return 0.0
        p1 = self.history[-2].get(landmark_idx)
        p2 = self.history[-1].get(landmark_idx)
        if p1 and p2:
            return ((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2) ** 0.5
        return 0.0
