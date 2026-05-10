#!/bin/bash
set -euxo pipefail

LOG=/var/log/hermes-startup.log
exec > >(tee -a "$LOG") 2>&1

# Wait for the NVIDIA driver to finish installing (DLVM does this on first boot).
for i in $(seq 1 60); do
  if nvidia-smi >/dev/null 2>&1; then break; fi
  sleep 10
done
nvidia-smi

# Ensure docker + nvidia-container-toolkit are usable. DLVM ships them; install if missing.
if ! command -v docker >/dev/null; then
  apt-get update
  apt-get install -y docker.io
fi
systemctl enable --now docker

HF_ENV=()
if [ -n "${hf_token_secret_id}" ]; then
  HF_TOKEN=$(gcloud secrets versions access latest --secret="${hf_token_secret_id}")
  HF_ENV=(-e "HUGGING_FACE_HUB_TOKEN=$HF_TOKEN")
fi

mkdir -p /opt/hf-cache

docker pull ${vllm_image}
docker rm -f hermes 2>/dev/null || true

docker run -d --restart=unless-stopped \
  --name hermes \
  --gpus all \
  --shm-size=8g \
  -p ${api_port}:8000 \
  "$${HF_ENV[@]}" \
  -v /opt/hf-cache:/root/.cache/huggingface \
  ${vllm_image} \
  --model ${model_id} \
  --served-model-name ${served_model_name} \
  --host 0.0.0.0 \
  --port 8000 \
  ${extra_vllm_args}
