export interface OcrResult {
  lines: TextLine[];
  metadata: {
    source_file: string;
    processed_at: string;
    model: string;
    needs_review: boolean;
  };
}

export interface TextLine {
  id: string;
  text: string;
  confidence: number;
  needs_review: boolean;
  bounding_box?: BoundingBox;
}

export interface BoundingBox {
  x: number;
  y: number;
  width: number;
  height: number;
}
