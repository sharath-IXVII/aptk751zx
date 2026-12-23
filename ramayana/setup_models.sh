#!/bin/bash
# Ready-made picture engine + open model weights. Needs GH_TOKEN (to read the public release list).
set -e
mkdir -p /tmp/sd /tmp/m
if ! ls /tmp/sd/sd-cli >/dev/null 2>&1; then
  url=$(gh api "repos/leejet/stable-diffusion.cpp/releases?per_page=15" --jq '[.[].assets[]|select(.name|test("bin-Linux-Ubuntu-24.04-x86_64.zip$"))][0].browser_download_url')
  echo "engine: $url"; curl -fsSL "$url" -o /tmp/sd.zip; unzip -qo /tmp/sd.zip -d /tmp/sd; chmod +x /tmp/sd/sd-cli
fi
/tmp/sd/sd-cli --version || true
pip install -q "huggingface_hub<1"
python - "$@" <<'P'
import shutil, sys
from pathlib import Path
from huggingface_hub import HfApi, hf_hub_download
def get(repo, want, out):
    if Path("/tmp/m/" + out).exists(): return
    fs = HfApi().list_repo_files(repo); f = next((f for w in want for f in fs if w.lower() in f.lower()), None)
    print(repo, f or fs, flush=True); shutil.move(Path(hf_hub_download(repo, f)).resolve(), "/tmp/m/" + out)
if "pictures" in sys.argv:
    get("leejet/FLUX.2-klein-4B-GGUF", ["Q8_0", "Q5", "Q4"], "model.gguf"); get("unsloth/Qwen3-4B-GGUF", ["Qwen3-4B-Q4_K_M"], "llm.gguf")
    get("Comfy-Org/flux2-dev", ["flux2-vae"], "vae.safetensors")
P
ls -la /tmp/m; free -g | head -2
