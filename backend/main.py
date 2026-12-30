import time
import uuid
import json
from backend.logging_config import logger

from fastapi import FastAPI, Request
from backend.api.jobs import router as jobs_router
from backend.database.init_db import initialize_database
from backend.monitoring_metrics import (
    HTTP_REQUESTS,
    HTTP_REQUEST_DURATION,
    metrics_app,
)

app = FastAPI(
    title="EDXSO Secure AI Studio",
    description="Secure asynchronous AI video generation platform",
    version="1.0.0",
)

app.include_router(jobs_router)

@app.on_event('startup')
def startup_event():
    initialize_database()
app.mount("/metrics", metrics_app)


@app.middleware("http")
async def collect_http_metrics(request: Request, call_next):
    request_id = request.headers.get('X-Request-ID') or str(uuid.uuid4())
    started = time.perf_counter()
    response = await call_next(request)
    elapsed = time.perf_counter() - started
    response.headers['X-Request-ID'] = request_id
    logger.info(json.dumps({'event': 'http_request', 'request_id': request_id, 'method': request.method, 'status': response.status_code, 'duration_seconds': round(elapsed, 4)}))

    route = request.scope.get("route")
    path = getattr(route, "path", "unmatched")

    HTTP_REQUESTS.labels(
        method=request.method,
        path=path,
        status=str(response.status_code),
    ).inc()

    HTTP_REQUEST_DURATION.labels(
        method=request.method,
        path=path,
    ).observe(elapsed)

    return response


@app.get("/")
def root():
    return {"message": "EDXSO Secure AI Studio", "status": "online"}


@app.get("/api/health")
def health():
    return {"api": "online", "mode": "development"}
