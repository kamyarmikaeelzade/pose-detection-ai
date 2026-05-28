import numpy as np

class AngleCalculator:
    @staticmethod
    def calculate(a, b, c):
        """Calculate angle at point b given three (x,y) points."""
        a, b, c = np.array(a), np.array(b), np.array(c)
        ba = a - b
        bc = c - b
        cosine = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-6)
        return np.degrees(np.arccos(np.clip(cosine, -1.0, 1.0)))

