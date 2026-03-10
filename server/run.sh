#!/usr/bin/env bash
set -e
export PADDLE_PDX_CACHE_HOME=/Volumes/T7/.paddleocr-cache
export PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK=True
cd /Volumes/T7/sQribe/server
source .venv/bin/activate
uvicorn main:app --host 127.0.0.1 --port 8001 --reload
