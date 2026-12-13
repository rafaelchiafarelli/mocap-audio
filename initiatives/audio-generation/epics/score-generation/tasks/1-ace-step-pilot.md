# 1. ACE-Step 1.5 pilot

- **Status:** Done (2026-12-13)
- **Contract:**
  - In: a pinned ACE-Step 1.5 model version, checked commercial-use weights
    license, Python environment, CUDA 12.8 torch build, neutral prompt, seed and
    generation settings
  - Requires: RTX 4080 with 16 GB VRAM on the processing PC; separate
    generator environment; Docker image pinned to the upstream ACE-Step commit
    and a lockfile; no use of the shared `.venv` for generator dependencies
  - Delivers: one short neutral prototype WAV/MP3, one run log, a Dockerfile,
    a reproducible run command, and a review
    copy under `/mnt/g/mocap-studio-downloads/review/<YYYY-MM-DD>/`
- **Dependencies:**
  - ACE-Step 1.5 upstream repository at commit `ca1e85fe9430179831e6bc6be790c332190a3866`
  - Model `ACE-Music/Ace-Step1.5` at revision `19671f406d603126926c1b7e2adc169acbcade22`
  - Docker Engine with NVIDIA Container Toolkit and CUDA 12.8.1
  - Base image digest `sha256:24c8e3581ea6330038b0d374920721983312627f8adbfcf390bdb4b399d280ed`
  - CUDA-compatible NVIDIA driver
  - `/mnt/g/mocap-studio-downloads/models/<name>/<version>/`
  - `G:\mocap-studio-downloads\review\<date>\`
- **Pre-work:**
  - The upstream MIT LICENSE and Hugging Face model card license both resolve to MIT
  - Pin the exact model and ACE-Step code revisions above
  - Use Docker; do not install ACE-Step into the shared `.venv`
  - Record SHA256 hashes for every weight file
  - Confirm Python, torch/CUDA, VRAM and runtime assumptions on the processing PC
  - Prepare a neutral test prompt that contains no film title, character or creative approval
- **Decisions for Rafael:**
  - Docker with a hashed lockfile was approved for the pilot.
  - Base image and upstream revisions are pinned above.
  - Confirm that the current public survey remains sufficient as a license
    source before downloading or running weights.
- **Out of scope:**
  - MOSS-SoundEffect, Chatterbox, Kokoro, Foley and stem separation
  - Film cue sheets, scene direction or creator approval
  - Dashboard integration
  - Other generator Dockerfiles
  - Releasing an approved score
- **Gate:**
  - The run completes with the exact model and license recorded
  - VRAM and wall-clock runtime are measured
  - Seed and settings reproduce the output
  - The output is labeled `prototype`
  - A Windows review path is returned and no review artifact is committed
- **Gate passed (2026-12-13):**
  - Docker image built with CUDA 12.8.1, upstream commit
    `ca1e85fe9430179831e6bc6be790c332190a3866` and the pinned `uv.lock`
  - RTX 4080 SUPER measured at 16,376 MiB total; 13,070 MiB used during the pilot
  - Model revision `19671f406d603126926c1b7e2adc169acbcade22` was used; 26 model
    files were hashed and cache metadata was excluded
  - Generation completed in 224.735 s
  - Seed `20261213`, 10 s, 8 inference steps, turbo, one batch
  - Prototype:
    `G:\mocap-studio-downloads\review\20261213\20261213_01_ace-step-pilot-prototype.wav`
  - Run log:
    `G:\mocap-studio-downloads\review\20261213\20261213_01_ace-step-pilot-notes.json`
  - WAV SHA256:
    `37bd820df75d66bf89eb88908b778a209d3ae992773c8540b065d8aa3c99775d`
- **Tests:**
  - Run the repository's existing relevant checks
  - Validate the run log against a documented local format
  - Verify the review file is outside the Git worktree
  - Confirm no weights or generated audio are tracked
