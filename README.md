# Prescription Validation API

Validates a prescription image for clarity, seal/letterhead/layout detection
(YOLOv11), and QR code presence — returns one JSON response with a
millisecond response time.

## 1. Setup

```bash
cd prescription-validation-api
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 2. Add your files

- Copy your trained weights to `models/seal_detector.pt`
- Copy your Roboflow export's `data.yaml` (and train/valid/test folders if you
  want to re-run validation) into `data/`
- Drop a handful of test prescription images into `tests/test_images/`

## 3. Get accuracy metrics (mAP, precision, recall)

```bash
python scripts/validate_model.py
```

**Expected output** (numbers will be yours):
```
Ultralytics YOLOv11 ... 
Class     Images  Instances  P      R      mAP50  mAP50-95
all       30      45         0.91   0.87   0.93   0.71
seal      30      15         0.95   0.90   0.96   0.75
letterhead 30     15         0.89   0.85   0.91   0.68
layout    30      15         0.90   0.86   0.92   0.70

{
  "mAP50": 0.93,
  "mAP50-95": 0.71,
  "precision": 0.91,
  "recall": 0.87,
  "per_class_AP50": {
    "seal": 0.96,
    "letterhead": 0.91,
    "layout": 0.92
  }
}

Saved to results/validation_metrics.json
```

This is your **accuracy score** for the report — `mAP50` is the usual headline
number to quote.

## 4. Run the API server

```bash
uvicorn app.main:app --reload
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

Leave this running in its own terminal.

## 5. Test the API with a single image

In a **second terminal** (same venv activated):

```bash
python tests/test_api.py tests/test_images/sample1.jpg
```

**Expected output:**
```
Status code: 200
Full round-trip time: 342.15 ms
Response body:
{
  'clarity_score': {'sharpness_score': 245.3, 'is_blurry': False},
  'seal_detection': [
      {'class': 'seal', 'confidence': 0.94, 'bbox': [120.5, 80.2, 210.7, 160.9]},
      {'class': 'letterhead', 'confidence': 0.88, 'bbox': [10.0, 5.0, 400.0, 60.0]}
  ],
  'qr_code': {'found': True, 'data': 'RX-2026-00123'},
  'model_inference_time_ms': 58.42,
  'total_response_time_ms': 71.09
}
```

- `model_inference_time_ms` = YOLO inference only
- `total_response_time_ms` = clarity + seal detection + QR combined (server-side)
- `Full round-trip time` (printed by the test script) = network + server time, measured from the client

You can also test it with `curl`:
```bash
curl -X POST "http://127.0.0.1:8000/validate-prescription" \
  -F "file=@tests/test_images/sample1.jpg"
```

Or open `http://127.0.0.1:8000/docs` in a browser — FastAPI auto-generates a
Swagger UI where you can upload a file and see the response directly (handy
even though you said no UI needed — this one's free and built-in).

## 6. Benchmark response time across many images

```bash
python scripts/benchmark_response_time.py
```

**Expected output:**
```
sample1.jpg: 58.42 ms
sample2.jpg: 61.10 ms
sample3.jpg: 55.87 ms
...

Summary:
{
  "num_images": 20,
  "avg_ms": 59.3,
  "min_ms": 54.2,
  "max_ms": 68.9
}

Saved to results/benchmark_results.json
```

This is your **response time** figure — report the average, and mention
min/max to show consistency.

## 7. Where results are saved

```
results/validation_metrics.json     <- accuracy (mAP, precision, recall)
results/benchmark_results.json      <- response time (avg/min/max ms)
```

Both are plain JSON, so you can paste them directly into a report or plot
them with matplotlib/pandas if you want charts.

## Folder structure

```
prescription-validation-api/
├── models/seal_detector.pt
├── data/data.yaml (+ train/valid/test/)
├── app/
│   ├── main.py
│   ├── config.py
│   ├── detectors/{seal_detector,clarity_checker,qr_reader}.py
│   ├── schemas/response_models.py
│   └── utils/{image_utils,timing}.py
├── scripts/{validate_model,benchmark_response_time}.py
├── tests/{test_api.py, test_images/}
├── results/{validation_metrics.json, benchmark_results.json}
├── requirements.txt
└── README.md
```
