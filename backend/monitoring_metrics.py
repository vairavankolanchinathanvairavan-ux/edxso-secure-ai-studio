from prometheus_client import Counter, Histogram, make_asgi_app

HTTP_REQUESTS = Counter(
    "edxso_http_requests_total",
    "Total HTTP requests",
    ["method", "path", "status"],
)

HTTP_REQUEST_DURATION = Histogram(
    "edxso_http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["method", "path"],
    buckets=(0.01, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, 10),
)

metrics_app = make_asgi_app()
