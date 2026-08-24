import httpx
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse, StreamingResponse


UPSTREAM = "http://127.0.0.1:8001"
client = httpx.AsyncClient(timeout=None)
app = FastAPI()


@app.on_event("shutdown")
async def shutdown() -> None:
    await client.aclose()


@app.get("/ping")
async def ping() -> Response:
    try:
        response = await client.get(f"{UPSTREAM}/health", timeout=2)
        if response.status_code == 200:
            return JSONResponse({"status": "healthy"})
    except httpx.HTTPError:
        pass
    return JSONResponse({"status": "initializing"}, status_code=503)


@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"])
async def proxy(request: Request, path: str) -> Response:
    body = await request.body()
    headers = {
        key: value
        for key, value in request.headers.items()
        if key.lower() not in {"host", "content-length", "connection"}
    }
    upstream_request = client.build_request(
        request.method,
        f"{UPSTREAM}/{path}",
        params=request.query_params,
        headers=headers,
        content=body,
    )
    upstream_response = await client.send(upstream_request, stream=True)
    response_headers = {
        key: value
        for key, value in upstream_response.headers.items()
        if key.lower() not in {"content-length", "connection", "transfer-encoding"}
    }
    if "text/event-stream" in upstream_response.headers.get("content-type", ""):
        async def stream():
            try:
                async for chunk in upstream_response.aiter_raw():
                    yield chunk
            finally:
                await upstream_response.aclose()

        return StreamingResponse(
            stream(),
            status_code=upstream_response.status_code,
            headers=response_headers,
        )
    try:
        content = await upstream_response.aread()
        return Response(
            content=content,
            status_code=upstream_response.status_code,
            headers=response_headers,
            media_type=upstream_response.headers.get("content-type"),
        )
    finally:
        await upstream_response.aclose()
