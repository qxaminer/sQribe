import os
import sys

# Must be set BEFORE importing paddleocr
os.environ["PADDLE_PDX_CACHE_HOME"] = "/Volumes/T7/.paddleocr-cache"

print(f"Cache dir: {os.environ['PADDLE_PDX_CACHE_HOME']}")
print("Importing PaddleOCR...")

from paddleocr import PaddleOCR

print("Instantiating OCR — this triggers model download on first run...")

ocr = PaddleOCR(
    text_detection_model_name="PP-OCRv5_mobile_det",
    text_recognition_model_name="PP-OCRv5_mobile_rec",
    device="cpu",
    lang="en"
)

print("Done. Verifying cache location...")
cache = os.environ["PADDLE_PDX_CACHE_HOME"]
for root, dirs, files in os.walk(cache):
    level = root.replace(cache, "").count(os.sep)
    indent = "  " * level
    print(f"{indent}{os.path.basename(root)}/")
    if level < 3:
        for f in files:
            print(f"{indent}  {f}")

print("\nModel download complete.")
