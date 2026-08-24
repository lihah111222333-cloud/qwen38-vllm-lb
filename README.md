# Qwen3.8 vLLM Load Balancer

Runpod Load Balancing wrapper for `vllm/vllm-openai:v0.27.1`.

The proxy adds the `/ping` health route required by Runpod and transparently
forwards OpenAI-compatible routes, including streaming Responses API requests.
Closing a downstream stream closes the upstream vLLM response as well.

No model weights, API keys, or account credentials are stored in this repository.
