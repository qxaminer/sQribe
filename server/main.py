import os
import tempfile
from datetime import datetime, timezone

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from ocr import run_ocr
from parser import parse_to_textlines

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten for production
    allow_methods=["POST"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ocr")
async def ocr_endpoint(file: UploadFile = File(...)):
    contents = await file.read()

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=os.path.splitext(file.filename or ".jpg")[1] or ".jpg"
    ) as tmp:
        tmp.write(contents)
        tmp_path = tmp.name

    try:
        raw = run_ocr(tmp_path)
        lines = parse_to_textlines(raw)
    finally:
        os.unlink(tmp_path)

    needs_review = any(line["needs_review"] for line in lines)

    return {
        "lines": lines,
        "metadata": {
            "source_file": file.filename,
            "processed_at": datetime.now(timezone.utc).isoformat(),
            "model": "PP-OCRv5_mobile",
            "needs_review": needs_review,
        }
    }
