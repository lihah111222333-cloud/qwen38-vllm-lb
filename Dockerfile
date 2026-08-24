FROM vllm/vllm-openai:v0.27.1

RUN python3 -m pip install --no-cache-dir "fastokens>=0.2.0"

WORKDIR /app
COPY proxy.py start.sh /app/
RUN chmod 755 /app/start.sh

ENTRYPOINT []
CMD ["/app/start.sh"]
