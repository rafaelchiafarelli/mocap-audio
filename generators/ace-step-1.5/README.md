# ACE-Step 1.5 pilot

This directory builds the pinned ACE-Step 1.5 pilot. It does not store model
weights or generated audio.

Pinned inputs:

- upstream commit: `ca1e85fe9430179831e6bc6be790c332190a3866`
- model repository: `ACE-Music/Ace-Step1.5`
- model revision: `19671f406d603126926c1b7e2adc169acbcade22`
- upstream dependency lock: `uv.lock`
- CUDA base digest: `sha256:24c8e3581ea6330038b0d374920721983312627f8adbfcf390bdb4b399d280ed`
- code and weights license: MIT

Run:

```bash
bash generators/ace-step-1.5/run.sh
```

Launch the official Gradio UI for manual experiments:

```bash
bash generators/ace-step-1.5/run-ui.sh
```

Then open `http://localhost:7860`. The browser UI and all generation remain
local: Docker uses the NVIDIA GPU on this machine.

Weights are stored outside Git under
`/mnt/g/mocap-studio-downloads/models/ace-step-1.5/19671f406d603126926c1b7e2adc169acbcade22/`.
The clip and JSON run log are written to
`G:\mocap-studio-downloads\review\<YYYY-MM-DD>\`.
