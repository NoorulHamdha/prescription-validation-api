import cv2


class ClarityChecker:
    """
    Basic blur/clarity scoring using the variance of the Laplacian.
    Higher score = sharper image. Replace this with your existing
    clarity-check logic if it's more detailed than this.
    """

    def __init__(self, blur_threshold: float = 100.0):
        self.blur_threshold = blur_threshold

    def check(self, image) -> dict:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        variance = cv2.Laplacian(gray, cv2.CV_64F).var()

        return {
            "sharpness_score": round(float(variance), 2),
            "is_blurry": bool(variance < self.blur_threshold),
        }
