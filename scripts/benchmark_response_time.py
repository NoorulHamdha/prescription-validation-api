"""
Run inference over every image in tests/test_images/ and report
avg / min / max response time in milliseconds.

Usage:
    python scripts/benchmark_response_time.py
"""
import glob
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.detectors.seal_detector import SealDetector


def main():
    detector = SealDetector()

    image_paths = glob.glob("tests/test_images/*.jpg") + glob.glob("tests/test_images/*.png")
    if not image_paths:
        print("No images found in tests/test_images/. Add some prescription images first.")
        return

    times = []
    for path in image_paths:
        result = detector.predict(path)
        times.append(result["response_time_ms"])
        print(f"{os.path.basename(path)}: {result['response_time_ms']} ms")

    summary = {
        "num_images": len(times),
        "avg_ms": round(sum(times) / len(times), 2),
        "min_ms": round(min(times), 2),
        "max_ms": round(max(times), 2),
    }

    os.makedirs("results", exist_ok=True)
    out_path = os.path.join("results", "benchmark_results.json")
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=2)

    print("\nSummary:")
    print(json.dumps(summary, indent=2))
    print(f"\nSaved to {out_path}")


if __name__ == "__main__":
    main()
