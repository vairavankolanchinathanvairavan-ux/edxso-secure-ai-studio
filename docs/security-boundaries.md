# Security Trust Boundary Diagram

```mermaid
flowchart LR
    B[Untrusted Browser] -->|API Key + Input| API[FastAPI Gateway]

    subgraph Application Network
      API --> DB[(PostgreSQL)]
      API --> R[(Redis)]
      R --> W[Celery Worker]
      W --> DB
    end

    subgraph Monitoring
      API --> P[Prometheus]
      P --> G[Grafana]
    end

    CI[GitHub Actions CI] --> API

    style B fill:#ffe0e0,stroke:#cc0000
    style API fill:#dceeff,stroke:#0066cc
    style DB fill:#ddffdd,stroke:#008800
