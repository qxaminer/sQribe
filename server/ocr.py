import os
os.environ["PADDLE_PDX_CACHE_HOME"] = "/Volumes/T7/.paddleocr-cache"
os.environ["PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK"] = "True"

from paddleocr import PaddleOCR

_ocr = None

def get_ocr():
    global _ocr
    if _ocr is None:
        _ocr = PaddleOCR(
            text_detection_model_name="PP-OCRv5_mobile_det",
            text_recognition_model_name="PP-OCRv5_mobile_rec",
            device="cpu",
            lang="en"
        )
    return _ocr


def run_ocr(image_path: str) -> list[dict]:
    """
    Run OCR on image_path.
    Returns list of dicts: {text, confidence, bbox}
    bbox is a list of 4 [x, y] points (polygon).
    """
    ocr = get_ocr()
    result = ocr.predict(image_path)

    lines = []
    for res in result:
        # PaddleOCR v3 result: parallel lists on an OCRResult object
        texts = res["rec_texts"]
        scores = res["rec_scores"]
        polys = res["rec_polys"]

        for text, confidence, poly in zip(texts, scores, polys):
            lines.append({
                "text": text,
                "confidence": float(confidence),
                "bbox": poly.tolist(),  # list of [[x,y], [x,y], [x,y], [x,y]]
            })
    return lines
