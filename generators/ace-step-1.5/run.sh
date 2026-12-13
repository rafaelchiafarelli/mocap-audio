#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

STAMP="$(date +%Y%m%d)"
MODELS="/mnt/g/mocap-studio-downloads/models/ace-step-1.5/19671f406d603126926c1b7e2adc169acbcade22"
REVIEW="/mnt/g/mocap-studio-downloads/review/${STAMP}"

mkdir -p "$MODELS" "$REVIEW"

docker build -t mocap-audio/ace-step-1.5:ca1e85f .
docker run --rm --gpus all \
  -e MODELS_DIR=/models \
  -e REVIEW_DIR=/review \
  -e HOST_MODELS_DIR="$MODELS" \
  -e HOST_REVIEW_DIR="$REVIEW" \
  -v "$MODELS:/models" \
  -v "$REVIEW:/review" \
  mocap-audio/ace-step-1.5:ca1e85f
