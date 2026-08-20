"""
Quick manual test against the RUNNING API (start the server first with
`uvicorn app.main:app --reload`).

Usage:
    python tests/test_api.py path/to/prescription.jpg
"""
import sys
import time
import requests

API_URL = "http://127.0.0.1:8000/validate-prescription"


def main():
    if len(sys.argv) < 2:
        print("Usage: python tests/test_api.py <image_path>")
        return

    image_path = sys.argv[1]

    start = time.perf_counter()
    with open(image_path, "rb") as f:
        response = requests.post(API_URL, files={"file": f})
    round_trip_ms = round((time.perf_counter() - start) * 1000, 2)

    print("Status code:", response.status_code)
    print("Full round-trip time:", round_trip_ms, "ms")
    print("Response body:")
    print(response.json())


if __name__ == "__main__":
    main()
