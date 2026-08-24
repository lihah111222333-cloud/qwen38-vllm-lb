# Qwen3.8 vLLM Load Balancer

Runpod Load Balancing wrapper for `vllm/vllm-openai:v0.27.1`.

The proxy adds the `/ping` health route required by Runpod and transparently
forwards OpenAI-compatible routes, including streaming Responses API requests.
Closing a downstream stream closes the upstream vLLM response as well.

No model weights, API keys, or account credentials are stored in this repository.

Throughput tuning is controlled with environment variables:

- `PERFORMANCE_MODE=throughput` enables vLLM's high-concurrency kernel and batching profile.
- `OPTIMIZATION_LEVEL=3` selects the highest runtime optimization level.
- `API_SERVER_COUNT=2` parallelizes long-context input processing.
- `VLLM_USE_FASTOKENS=1` enables the Rust tokenizer backend included in the image.
- `SCHEDULER_WATERMARK` optionally reserves KV blocks to reduce preemption thrashing.
