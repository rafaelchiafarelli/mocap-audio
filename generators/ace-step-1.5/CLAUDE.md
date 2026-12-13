# generators/ace-step-1.5 - purpose

## Role

Pinned Docker pilot for ACE-Step 1.5 score generation.

## Entry points

- `Dockerfile`: CUDA 12.8.1 image, upstream commit and locked Python dependencies
- `run.sh`: host launcher for models and review paths
- `run-ui.sh`: host launcher for the official local Gradio UI
- `run_pilot.py`: model download, REST generation, run log and artifact copy

## Inputs -> Outputs

- Upstream commit `ca1e85fe9430179831e6bc6be790c332190a3866` -> pinned source in the image
- Hugging Face model revision `19671f406d603126926c1b7e2adc169acbcade22` -> external model cache
- Neutral prompt and seed `20261213` -> prototype WAV plus JSON run log in the review folder

## Files

- `Dockerfile`: base image, upstream checkout and `uv.lock` sync
- `uv.lock`: upstream dependency lock for Python 3.12
- `run.sh`: builds and runs the image with GPU, model and review mounts
- `run_pilot.py`: downloads the exact model revision, calls the ACE-Step API and records hashes and runtime
- `README.md`: setup and pinned-input documentation

## Key facts / gotchas

- Model weights belong under `/mnt/g/mocap-studio-downloads/models/`.
- Review output belongs directly under `/mnt/g/mocap-studio-downloads/review/<YYYY-MM-DD>/`.
- The generated audio and run log are prototypes, not approved material.
- The Dockerfile pins the CUDA image digest and upstream commit.

## Touchpoints

- `../../README.md`: repository policy
- `../../docs/local-audio-stack.md`: model and license survey
