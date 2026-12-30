import os
from prometheus_client import Gauge
from redis import Redis

QUEUE_LENGTH = Gauge(
    "edxso_queue_length",
    "Number of pending Celery tasks",
)


def update_queue_length():
    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    client = Redis.from_url(redis_url)

    try:
        pending = client.llen("celery")
        QUEUE_LENGTH.set(pending)
        return pending
    finally:
        client.close()
