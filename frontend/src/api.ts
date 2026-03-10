import type { OcrResult } from "./types";

const SERVER = "http://127.0.0.1:8001";

export async function runOcr(file: File): Promise<OcrResult> {
  const form = new FormData();
  form.append("file", file);

  const res = await fetch(`${SERVER}/ocr`, {
    method: "POST",
    body: form,
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`OCR request failed ${res.status}: ${text}`);
  }

  return res.json() as Promise<OcrResult>;
}
