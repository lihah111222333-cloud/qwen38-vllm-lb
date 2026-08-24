FROM ghcr.io/lihah111222333-cloud/qwen38-vllm-lb:0.27.1

WORKDIR /app
COPY proxy.py start.sh /app/
RUN chmod 755 /app/start.sh

ENTRYPOINT []
CMD ["/app/start.sh"]
