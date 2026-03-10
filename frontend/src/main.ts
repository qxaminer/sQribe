import { runOcr } from "./api";
import type { OcrResult } from "./types";

const dropzone = document.createElement("div");
dropzone.id = "dropzone";
dropzone.textContent = "Drop an image here or click to upload";
dropzone.style.cssText =
  "border:2px dashed #ccc;padding:2rem;cursor:pointer;text-align:center;";

const input = document.createElement("input");
input.type = "file";
input.accept = "image/*";
input.style.display = "none";

const output = document.createElement("pre");
output.id = "output";

document.getElementById("app")!.append(dropzone, input, output);

dropzone.addEventListener("click", () => input.click());

dropzone.addEventListener("dragover", (e) => {
  e.preventDefault();
  dropzone.style.borderColor = "#000";
});

dropzone.addEventListener("dragleave", () => {
  dropzone.style.borderColor = "#ccc";
});

dropzone.addEventListener("drop", (e) => {
  e.preventDefault();
  dropzone.style.borderColor = "#ccc";
  const file = e.dataTransfer?.files[0];
  if (file) processFile(file);
});

input.addEventListener("change", () => {
  const file = input.files?.[0];
  if (file) processFile(file);
});

async function processFile(file: File): Promise<void> {
  output.textContent = "Processing...";
  try {
    const result: OcrResult = await runOcr(file);
    output.textContent = JSON.stringify(result, null, 2);
  } catch (err) {
    output.textContent = `Error: ${err}`;
  }
}
