from fastapi import FastAPI, UploadFile, File, HTTPException

from app.detectors.seal_detector import SealDetector
from app.detectors.clarity_checker import ClarityChecker
from app.utils.image_utils import decode_image
from app.utils.timing import timer_ms

app = FastAPI(title="Prescription Validation API")

# Loaded ONCE at startup — not per-request.
seal_detector = SealDetector()
clarity_checker = ClarityChecker()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/validate-prescription")
async def validate_prescription(file: UploadFile = File(...)):
    file_bytes = await file.read()

    try:
        image = decode_image(file_bytes)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    with timer_ms() as total_timer:
        seal_result = seal_detector.predict(image)
        clarity_result = clarity_checker.check(image)

    return {
        "clarity_score": clarity_result,
        "seal_detection": seal_result["detections"],
        "model_inference_time_ms": seal_result["response_time_ms"],
        "total_response_time_ms": total_timer["elapsed_ms"],
    }
