# sQribe — Offline Handwriting OCR Tool

**CRCP6330 Midterm Project**
**Fields (@fieldsofview) — MS Creative Technology, SMU 2027**

---

## What It Does

sQribe scans a photo or image of freeform handwritten notes and returns structured JSON — verbatim text, confidence scores, and bounding boxes. No internet connection required. No assumptions about note structure.

Input: an image of handwritten notes
Output: machine-readable JSON with every line of text and a confidence score per line

---

## Why It Exists

Handwritten notes are a primary thinking medium. Most OCR tools assume printed text, structured layouts, or cloud connectivity. sQribe makes none of those assumptions. It is designed for the kind of freeform, margin-heavy, cross-linked notes that people actually write.

The offline-first constraint is intentional: notes are personal. They should not need to leave the device to be read.

---

## Course Concepts Applied

| Concept | Where |
|---|---|
| **Canvas API** | `frontend/src/preprocess.ts` — image preprocessing before OCR (contrast, grayscale normalization) |
| **File API** | `frontend/src/upload.ts` — drag-and-drop file ingestion, FileReader |
| **TypeScript (strict)** | All frontend files compiled in strict mode; `OcrResult` and `TextLine` interfaces enforce the output contract |
| **async/await + fetch** | `frontend/src/api.ts` — non-blocking POST to OCR backend, loading state management |
| **Client/server architecture** | Vite frontend (port 5173) ↔ FastAPI backend (port 8001); clean separation of concerns |

---

## Example Output

![sQribe OCR output](examples/sQribeExample.pdf)

The tool processes a handwritten image and returns structured JSON in the browser. Each line gets a UUID, verbatim text, a confidence score, and a bounding box.

The `needs_review` flag surfaces uncertainty — any line with confidence below 0.8 is flagged. The tool fails loudly rather than silently. In the example above, lines like "oo so I wrote wmy o wn song." score 0.76 and are correctly flagged, while cleaner lines score above 0.8 and pass without review.

```json
{
  "lines": [
    {
      "id": "53e7f671-5637-4199-b3fb-c08a9402790c",
      "text": "oo so I wrote wmy o wn song.",
      "confidence": 0.7635,
      "needs_review": true,
      "bounding_box": { "x": 82, "y": 30, "width": 811, "height": 118 }
    },
    {
      "id": "6a921bf5-bbdc-4f13-a65a-dfe2703f890e",
      "text": "in that's why, l weote my",
      "confidence": 0.818,
      "needs_review": false,
      "bounding_box": { "x": 86, "y": 441, "width": 900, "height": 118 }
    }
  ],
  "metadata": {
    "source_file": "notes_sample.jpg",
    "processed_at": "2026-03-10T17:35:00Z",
    "model": "PP-OCRv5_mobile_det + PP-OCRv5_mobile_rec",
    "needs_review": true
  }
}
```

---

## Stack

**Frontend**
- TypeScript (strict), Vanilla TS — no framework
- Canvas API, File API, Vite
- Port 5173

**Backend**
- Python 3.12, FastAPI + Uvicorn
- PaddleOCR v3 (PP-OCRv5 mobile models — CPU only, RPi5-deployable)
- Port 8001

**Target hardware**
- Dev: Mac Mini M4, 16GB RAM
- Deploy: Raspberry Pi 5, 8GB RAM — no GPU required

---

## Running It

**Backend**
```bash
cd server
bash run.sh
```

**Frontend**
```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`, drop in an image, get JSON.

Model weights are not included in this ZIP (several hundred MB). Run `python server/download_models.py` once to fetch them locally.

---

## Design Principles

- **Offline-first** — no external API calls during inference
- **Fail loudly** — confidence scores surface uncertainty; nothing is silently discarded
- **No interpretation** — output is verbatim text; the tool reads, it does not editorialize
- **Separation of concerns** — frontend handles image manipulation, backend handles OCR and serialization only

---

## Project Structure

```
sQribe/
  frontend/
    index.html
    vite.config.ts
    src/
      main.ts          # entry point
      types.ts         # OcrResult, TextLine interfaces
      upload.ts        # File API, drag-and-drop
      preprocess.ts    # Canvas API image preprocessing
      api.ts           # async fetch to backend
      results.ts       # render JSON output
      export.ts        # download result as .json
  server/
    main.py            # FastAPI app, /ocr endpoint
    ocr.py             # PaddleOCR v3 wrapper
    parser.py          # OcrResult serialization
    requirements.txt
    run.sh
    download_models.py
  samples/
    notes_sample.jpg        # input scan
    notes_sample.json       # output JSON
  examples/
    sQribe-ocr-output.png   # browser screenshot showing JSON output
  README.md
```
