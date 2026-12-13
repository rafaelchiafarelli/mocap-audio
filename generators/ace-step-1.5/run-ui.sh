#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

MODELS="/mnt/g/mocap-studio-downloads/models/ace-step-1.5/19671f406d603126926c1b7e2adc169acbcade22"

mkdir -p "$MODELS"

docker build -t mocap-audio/ace-step-1.5:ca1e85f .
docker rm -f mocap-audio-ace-step-ui >/dev/null 2>&1 || true
docker run --detach \
  --name mocap-audio-ace-step-ui \
  --gpus all \
  -p 127.0.0.1:7860:7860 \
  -v "$MODELS:/app/checkpoints" \
  --entrypoint uv \
  mocap-audio/ace-step-1.5:ca1e85f \
  run acestep \
  --server-name 0.0.0.0 \
  --port 7860 \
  --device cuda \
  --config_path acestep-v15-turbo \
  --lm_model_path acestep-5Hz-lm-0.6B \
  --download-source huggingface

echo "ACE-Step UI starting: http://localhost:7860"
echo "Container: mocap-audio-ace-step-ui"
echo "Stop: docker rm -f mocap-audio-ace-step-ui"
