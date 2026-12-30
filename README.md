# EDXSO Secure AI Studio

A DevSecOps assessment project demonstrating secure API development,
background job processing, monitoring, security scanning and deployment.

## Technology Stack

- Python + FastAPI
- Celery + Redis
- PostgreSQL
- Docker Compose
- Prometheus + Grafana
- k6
- Gitleaks + Trivy + pip-audit

## Start

Configure `.env` using `.env.example`, then run:

    docker compose up -d --build

## Services

- API: http://localhost:8002
- Health: http://localhost:8002/api/health
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

## Tests

    docker exec edxso-api python -m pytest -q tests/

## Reports

- reports/load-test-report.md
- reports/final-validation.md
- docs/architecture.md
- docs/incident-postmortem.md
- docs/security-boundaries.md
- security/attack-surface.md

## Actual Validation

- Automated tests: 5 passed, 0 failed, 3 warnings.
- Health endpoint load test: 1,210 requests.
- Maximum configured virtual users: 50.
- p95 latency: 6.73 ms.
- HTTP failures: 0%.

## Security

This is an assessment MVP. Do not commit `.env`, secrets or database backups.
Not yet production-ready for multi-user deployment.

## AI Disclosure

AI assistance was used for implementation guidance, debugging and documentation.
