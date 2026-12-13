# 1. ACE-Step 1.5 pilot

- **Status:** Open
- **Contract:**
  - In: a pinned ACE-Step 1.5 model version, checked commercial-use weights
    license, Python environment, CUDA 12.8 torch build, neutral prompt, seed and
    generation settings
  - Requires: RTX 4080 with 16 GB VRAM on the processing PC; separate
    generator environment; no use of the shared `.venv` for generator dependencies
  - Delivers: one short neutral prototype WAV/MP3, one run log, and a review
    copy under `/mnt/g/mocap-studio-downloads/review/<YYYY-MM-DD>/`
- **Dependencies:**
  - ACE-Step 1.5 upstream repository and model weights
  - CUDA-compatible NVIDIA driver
  - `/mnt/g/mocap-studio-downloads/models/<name>/<version>/`
  - `G:\mocap-studio-downloads\review\<date>\`
- **Pre-work:**
  - Verify the weights license directly, not only the repository code license
  - Pin an exact model and ACE-Step code version
  - Record SHA256 hashes for every weight file
  - Confirm Python, torch/CUDA, VRAM and runtime assumptions on the processing PC
  - Prepare a neutral test prompt that contains no film title, character or creative approval
- **Decisions for Rafael:**
  - The repository currently has a repo-local `.venv` bootstrap. The skill
    requires dependencies in Docker/lockfiles and would consider a generator
    venv divergent. This pilot may use an isolated environment for measurement,
    but retaining it as the normal installation must be decided with a Docker or
    lockfile follow-up.
  - Confirm that the current public survey remains sufficient as a license
    source before downloading or running weights.
- **Out of scope:**
  - MOSS-SoundEffect, Chatterbox, Kokoro, Foley and stem separation
  - Film cue sheets, scene direction or creator approval
  - Dashboard integration
  - Docker/hashed lockfile adoption, unless a follow-up task declares it
  - Releasing an approved score
- **Gate:**
  - The run completes with the exact model and license recorded
  - VRAM and wall-clock runtime are measured
  - Seed and settings reproduce the output
  - The output is labeled `prototype`
  - A Windows review path is returned and no review artifact is committed
- **Tests:**
  - Run the repository's existing relevant checks
  - Validate the run log against a documented local format
  - Verify the review file is outside the Git worktree
  - Confirm no weights or generated audio are tracked
