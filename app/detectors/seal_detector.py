from ultralytics import YOLO

from app.config import MODEL_PATH, CONF_THRESHOLD
from app.utils.timing import timer_ms


class SealDetector:
    """
    Wraps the trained YOLOv11 model (seal / letterhead / layout classes).
    Loads weights once at startup — do NOT instantiate this per-request.
    """

    def __init__(self, weights_path: str = MODEL_PATH, conf: float = CONF_THRESHOLD):
        self.model = YOLO(weights_path)
        self.conf = conf

    def predict(self, image) -> dict:
        """
        image: a numpy array (BGR, as returned by decode_image) or a file path.
        Returns detections + inference time in milliseconds.
        """
        with timer_ms() as t:
            results = self.model.predict(image, conf=self.conf, verbose=False)

        detections = []
        for box in results[0].boxes:
            detections.append({
                "class": self.model.names[int(box.cls)],
                "confidence": round(float(box.conf), 4),
                "bbox": [round(x, 2) for x in box.xyxy[0].tolist()],
            })

        return {
            "detections": detections,
            "response_time_ms": t["elapsed_ms"],
        }
