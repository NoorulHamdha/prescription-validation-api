import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "seal_detector.pt")
DATA_YAML = os.path.join(BASE_DIR, "data", "data.yaml")

CONF_THRESHOLD = 0.4
