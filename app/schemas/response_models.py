from typing import List, Optional
from pydantic import BaseModel


class Detection(BaseModel):
    class_: str
    confidence: float
    bbox: List[float]

    class Config:
        fields = {"class_": "class"}


class ClarityResult(BaseModel):
    sharpness_score: float
    is_blurry: bool


class ValidationResponse(BaseModel):
    clarity_score: ClarityResult
    seal_detection: List[dict]
    response_time_ms: float
