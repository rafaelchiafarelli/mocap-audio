# 2. ACE-Step web UI

- **Status:** Done (2026-12-13)
- **Contract:**
  - In: pinned ACE-Step Docker image, RTX 4080 SUPER, model revision already
    cached outside Git
  - Requires: Docker GPU passthrough, loopback-only browser access on port
    `7860`, the UI server bound to `0.0.0.0` inside the container
  - Delivers: a host launcher that starts ACE-Step's official Gradio UI, persists
    model checkpoints in the external model cache, and stops cleanly
- **Dependencies:**
  - Task 1: ACE-Step 1.5 pilot
  - Docker image `mocap-audio/ace-step-1.5:ca1e85f`
  - `/mnt/g/mocap-studio-downloads/models/ace-step-1.5/19671f406d603126926c1b7e2adc169acbcade22/`
- **Pre-work:**
  - Confirm the installed UI accepts `--server-name 0.0.0.0`
  - Confirm the default checkpoint layout can use the mounted model cache
  - Confirm port `7860` is not already occupied
- **Out of scope:**
  - A custom React control panel
  - Film-specific cue sheets or presets
  - Cloud generation
  - Voice-cloning consent and voice workflows
- **Gate:**
  - The UI is reachable from `http://localhost:7860`
  - The browser reports a local CUDA RTX 4080 SUPER initialization
  - The UI can generate a short neutral prototype
  - No weights or generated clips are committed
- **Gate passed (2026-12-13):**
  - Gradio UI is running in Docker at `http://localhost:7860`
  - Docker binding is loopback-only: `127.0.0.1:7860`
  - ACE-Step detected `NVIDIA GeForce RTX 4080 SUPER (16.0 GB)`
  - The UI was configured to use CUDA, the Turbo checkpoint and CPU offload
  - The same Docker image already passed the neutral 10-second pilot generation
  - Model checkpoints remain under `/mnt/g/mocap-studio-downloads/models/`
- **Tests:**
  - Validate Docker arguments and shell syntax
  - Verify port binding and GPU visibility inside the container
  - Verify UI startup with the host model cache mount
