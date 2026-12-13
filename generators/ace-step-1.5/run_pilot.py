import hashlib
import json
import os
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

import requests
from huggingface_hub import snapshot_download


MODEL_REPO = "ACE-Music/Ace-Step1.5"
MODEL_REVISION = "19671f406d603126926c1b7e2adc169acbcade22"
CODE_REVISION = "ca1e85fe9430179831e6bc6be790c332190a3866"
MODEL_LICENSE = "MIT"
PROMPT = "neutral instrumental ambient texture, soft synth pad, no vocals"
SEED = 20261213
DURATION = 10
INFERENCE_STEPS = 8
API_URL = "http://127.0.0.1:8001"


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


models_dir = Path(os.environ.get("MODELS_DIR", "/models"))
review_dir = Path(os.environ.get("REVIEW_DIR", "/review"))
host_models_dir = os.environ.get("HOST_MODELS_DIR", str(models_dir))
host_review_dir = os.environ.get("HOST_REVIEW_DIR", str(review_dir))
models_dir.mkdir(parents=True, exist_ok=True)
review_dir.mkdir(parents=True, exist_ok=True)

download_started = time.monotonic()
model_dir = snapshot_download(
    repo_id=MODEL_REPO,
    revision=MODEL_REVISION,
    local_dir=str(models_dir),
)
download_seconds = round(time.monotonic() - download_started, 3)

server = subprocess.Popen(
    [
        "uv",
        "run",
        "acestep-api",
        "--host",
        "127.0.0.1",
        "--port",
        "8001",
        "--download-source",
        "huggingface",
        "--no-init",
    ],
    cwd="/app",
)

try:
    for _ in range(120):
        try:
            response = requests.get(f"{API_URL}/health", timeout=2)
            if response.status_code == 200:
                break
        except requests.RequestException:
            pass
        time.sleep(1)
    else:
        raise RuntimeError("ACE-Step API did not become healthy")

    started = time.monotonic()
    payload = {
        "prompt": PROMPT,
        "model": "acestep-v15-turbo",
        "lyrics": "",
        "thinking": False,
        "audio_format": "wav",
        "audio_duration": DURATION,
        "inference_steps": INFERENCE_STEPS,
        "use_random_seed": False,
        "seed": SEED,
        "batch_size": 1,
    }
    submitted = requests.post(f"{API_URL}/release_task", json=payload, timeout=30)
    submitted.raise_for_status()
    submitted_json = submitted.json()
    task_id = submitted_json["data"]["task_id"]

    result = None
    for _ in range(600):
        queried = requests.post(
            f"{API_URL}/query_result",
            json={"task_id_list": [task_id]},
            timeout=30,
        )
        queried.raise_for_status()
        data = queried.json()["data"]
        records = data if isinstance(data, list) else data.get("records", [])
        record = next((item for item in records if item.get("task_id") == task_id), None)
        if record and record.get("status") == 1:
            result = record
            break
        if record and record.get("status") == 2:
            raise RuntimeError(f"ACE-Step generation failed: {record}")
        time.sleep(2)
    else:
        raise TimeoutError("ACE-Step generation timed out")

    candidates = sorted(
        Path("/app").rglob("*.wav"),
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )
    if not candidates:
        raise RuntimeError("ACE-Step did not return a WAV file")
    source = candidates[0]

    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    review_dir.mkdir(parents=True, exist_ok=True)
    clip = review_dir / f"{stamp}_01_ace-step-pilot-prototype.wav"
    shutil.copy2(source, clip)

    nvidia = subprocess.run(
        ["nvidia-smi", "--query-gpu=name,memory.total,memory.used,driver_version",
         "--format=csv,noheader,nounits"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    run_seconds = round(time.monotonic() - started, 3)

    weight_files = sorted(
        path for path in Path(model_dir).rglob("*")
        if path.is_file()
        and ".cache" not in path.relative_to(model_dir).parts
        and path.name not in (".gitattributes", "README.md")
    )
    weight_hashes = {
        str(path.relative_to(model_dir)): sha256(path)
        for path in weight_files
    }
    run_log = {
        "status": "prototype",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "code": {
            "repository": "https://github.com/ace-step/ACE-Step-1.5",
            "revision": CODE_REVISION,
            "license": "MIT",
        },
        "model": {
            "repository": MODEL_REPO,
            "revision": MODEL_REVISION,
            "license": MODEL_LICENSE,
            "license_url": "https://huggingface.co/ACE-Music/Ace-Step1.5",
            "local_dir": host_models_dir,
        },
        "prompt": PROMPT,
        "seed": SEED,
        "settings": {
            "model": "acestep-v15-turbo",
            "duration_seconds": DURATION,
            "inference_steps": INFERENCE_STEPS,
            "thinking": False,
            "batch_size": 1,
            "audio_format": "wav",
        },
        "runtime": {
            "download_seconds": download_seconds,
            "generation_seconds": run_seconds,
            "nvidia_smi": nvidia,
        },
        "output": {
            "path": str(Path(host_review_dir) / clip.name),
            "sha256": sha256(clip),
        },
        "weights": weight_hashes,
        "api_result": result,
    }
    log = review_dir / f"{stamp}_01_ace-step-pilot-notes.json"
    log.write_text(json.dumps(run_log, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(run_log, indent=2))
finally:
    server.terminate()
    try:
        server.wait(timeout=10)
    except subprocess.TimeoutExpired:
        server.kill()
