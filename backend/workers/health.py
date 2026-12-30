from prometheus_client import Gauge, start_http_server
from celery.signals import worker_ready, worker_shutdown

WORKER_UP = Gauge(
    "edxso_worker_up",
    "Whether the Celery worker is running",
)

_server_started = False


@worker_ready.connect
def mark_worker_ready(**kwargs):
    global _server_started

    WORKER_UP.set(1)

    if not _server_started:
        start_http_server(9101)
        _server_started = True


@worker_shutdown.connect
def mark_worker_shutdown(**kwargs):
    WORKER_UP.set(0)
