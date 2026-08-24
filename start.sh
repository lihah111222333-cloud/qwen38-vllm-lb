#!/bin/bash
set -euo pipefail

model_name="${MODEL_NAME:?MODEL_NAME is required}"

vllm serve "$model_name" \
  --host 127.0.0.1 \
  --port 8001 \
  --dtype "${DTYPE:-bfloat16}" \
  --max-model-len "${MAX_MODEL_LEN:-262144}" \
  --kv-cache-dtype "${KV_CACHE_DTYPE:-fp8}" \
  --gpu-memory-utilization "${GPU_MEMORY_UTILIZATION:-0.95}" \
  --max-num-seqs "${MAX_NUM_SEQS:-4}" \
  --max-num-batched-tokens "${MAX_NUM_BATCHED_TOKENS:-32768}" \
  --enable-chunked-prefill \
  --enable-prefix-caching \
  --async-scheduling \
  --reasoning-parser qwen3 \
  --tool-call-parser qwen3_coder \
  --enable-auto-tool-choice \
  --speculative-config '{"method":"mtp","num_speculative_tokens":3}' &

exec python3 -m uvicorn proxy:app --host 0.0.0.0 --port "${PORT:-8000}" --log-level info
