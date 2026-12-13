# mocap-audio - purpose

## Role

Local-first audio experimentation for the Mocap Studio workhorse. The
repository keeps reusable audio tooling and model survey data; it contains no
film-specific direction or approved generated material.

## Entry points

- `README.md`: repository purpose and working policy
- `scripts/bootstrap_local_audio.sh`: shared Python utility environment setup
- `docs/local-audio-stack.md`: model survey and license rules
- `initiatives/`: project planning hierarchy

## Inputs -> Outputs

- Shared analysis dependencies in `requirements-audio.txt` -> `.venv/`
- A film's creator-approved sound direction supplied from its film root -> prototype audio runs outside this repository
- Model weights and licenses -> `/mnt/g/mocap-studio-downloads/models/<name>/<version>/`
- Generated prototype clips -> the named film/task location or `G:\mocap-studio-downloads\review\<date>\` for Rafael's review

## Files

- `README.md`: public scope, purpose, layout and working policy
- `requirements-audio.txt`: shared audio utility dependencies
- `scripts/bootstrap_local_audio.sh`: creates only the shared `.venv`
- `docs/local-audio-stack.md`: surveyed generator choices, exclusions and license notes
- `models/README.md`: model-weight storage rule
- `outputs/README.md`: prototype output naming and metadata rule
- `playground/README.md`: local prompt and comparison experiment layout
- `scratch/README.md`: temporary experiment layout
- `initiatives/README.md`: active initiative index
- `generators/ace-step-1.5/`: pinned Docker pilot and run log contract

## Key facts / gotchas

- Generated audio is `prototype` until the creator approves it.
- Only commercially usable code and weights may be tested.
- Each generator gets an isolated environment; it must not share conflicting
  `torch` pins with another generator or the shared `.venv`.
- The repository is film-agnostic. It never stores film titles, scene names,
  cue IDs or creator decisions.
- Model weights, generated clips and review copies are not committed.

## Touchpoints

- Superproject: `mocap-studio/HANDOFF.md`
- Dependencies: `mocap-studio/DEPENDENCIES.md`
- Workflow rules: `.claude/skills/mocap-workflow/SKILL.md`
