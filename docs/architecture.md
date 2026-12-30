# EDXSO Secure AI Studio Architecture

```mermaid
flowchart TD
    U[User / Browser] -->|HTTPS + API Key| API[FastAPI API]

    API -->|Store Job| DB[(PostgreSQL)]
    API -->|Submit Task| R[(Redis Queue)]

    R --> W[Celery Worker]
    W -->|Update Job Status| DB
    W -->|Success Credit Debit| DB

    API -->|Metrics| P[Prometheus]
    W -->|Worker Logs| L[Structured JSON Logs]

    P --> G[Grafana Dashboard]
    P --> A[Alert Rules]

    subgraph Security Boundary
      API
      DB
      R
      W
    end

    CI[GitHub Actions] --> GS[Gitleaks]
    CI --> TA[Trivy]
    CI --> PA[pip-audit]
