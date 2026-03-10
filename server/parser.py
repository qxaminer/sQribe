import uuid


def parse_to_textlines(raw: list[dict]) -> list[dict]:
    """
    Convert raw PaddleOCR v3 detections to TextLine[]
    matching the OcrResult TypeScript interface.
    bbox is a 4-point polygon: [[x0,y0],[x1,y1],[x2,y2],[x3,y3]]
    """
    lines = []
    for item in raw:
        poly = item["bbox"]  # list of 4 [x, y] points
        x_coords = [p[0] for p in poly]
        y_coords = [p[1] for p in poly]
        confidence = item["confidence"]
        lines.append({
            "id": str(uuid.uuid4()),
            "text": item["text"],
            "confidence": round(confidence, 4),
            "needs_review": confidence < 0.8,
            "bounding_box": {
                "x": min(x_coords),
                "y": min(y_coords),
                "width": max(x_coords) - min(x_coords),
                "height": max(y_coords) - min(y_coords),
            }
        })
    return lines
