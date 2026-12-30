# EDXSO Secure AI Studio

A DevSecOps assessment MVP demonstrating secure API development, asynchronous background processing, containerized deployment, monitoring, load testing and automated security scanning.

## 1. Technology Stack

| Component | Technology |
|---|---|
| Backend API | Python, FastAPI |
| Background jobs | Celery |
| Message broker | Redis |
| Database | PostgreSQL |
| Deployment | Docker Compose |
| Monitoring | Prometheus, Grafana |
| Load testing | k6 |
| Security scanning | Gitleaks, Trivy, pip-audit |
| Testing | Pytest |
 
## 2. Architecture

The application uses a separate API and worker architecture.

1. Client submits a generation request to FastAPI.
2. API validates the request and queues a background job.
3. Celery worker processes the job through Redis.
4. PostgreSQL stores job status, users and credit transactions.
5. Prometheus collects application metrics.
6. Grafana provides monitoring dashboards.

See `docs/architecture.md` for the architecture documentation.

## 3. Project Setup

Requirements:
- Docker Desktop
- Git

Clone the repository:

```bash
git clone https://github.com/vairavankolanchinathanvairavan-ux/edxso-secure-ai-studio.git
cd edxso-secure-ai-studio
```

Create your local environment file if one does not already exist:

```bash
cp .env.example .env
```

Replace the placeholder values in `.env` with appropriate local development values. Never commit `.env` or real credentials.

Build and start the services:

```bash
docker compose up -d --build
```

Check service status:

```bash
docker compose ps
```

## 4. Service URLs

| Service | URL |
|---|---|
| API | http://localhost:8002 |
| API Health | http://localhost:8002/api/health |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

## 5. Automated Testing

Run the test suite inside the API container:

```bash
docker exec edxso-api python -m pytest -q tests/
```

Latest recorded result:
- 5 tests passed
- 0 failed
- 3 warnings

## 6. Load Testing Results

Tool: k6

Test target: API health endpoint.

| Metric | Actual result |
|---|---:|
| Maximum configured VUs | 50 |
| Total iterations | 1,210 |
| HTTP failure rate | 0% |
| Average latency | 3.46 ms |
| p95 latency | 6.73 ms |
| p95 threshold | Passed |

The test met the configured latency and HTTP failure thresholds.

**Limitation:** This test measures the health endpoint only. It does not establish generation-job throughput, worker capacity or production performance.

Full results: `reports/load-test-report.md`.

## 7. Security Validation

Security tools used:
- Gitleaks — secret scanning
- pip-audit — Python dependency vulnerability scanning
- Trivy — filesystem and container image scanning

Recorded results:

| Scan | Result |
|---|---|
| Gitleaks | No findings reported |
| pip-audit | No known vulnerabilities reported |
| Trivy filesystem scan | No HIGH/CRITICAL findings reported |
| Trivy full image scan | 53 HIGH, 0 CRITICAL |
| Trivy ignore-unfixed scan | 0 reported findings |

The full image scan still reports 53 HIGH findings. These remain documented for further review; the filtered scan does not mean the image is vulnerability-free.

See `evidence/security/` for scan evidence and `security/attack-surface.md` for the attack-surface assessment.

## 8. Incident Documentation

- `docs/incident-postmortem.md` — incident analysis and corrective actions.
- `docs/security-incident-runbook.md` — security incident response.
- `docs/security-boundaries.md` — security trust boundaries.
- `security/attack-surface.md` — application security assessment.

## 9. Known Limitations

This is an assessment MVP, not a production-ready multi-user platform.

- Authentication uses a demo API key.
- Multi-user identity and authorization require further implementation.
- Queue recovery and abandoned-job reconciliation require further validation.
- Generation throughput and worker capacity have not been benchmarked.
- The 53 HIGH image findings require continued review.
- Production secrets management, deployment controls and WAF configuration require further hardening.

Use synthetic data and local development credentials only.

## 10. AI Disclosure

AI assistance was used for implementation guidance, debugging, security analysis and documentation. Commands, application behavior and recorded test results were reviewed during development.

## 11. Repository

GitHub: https://github.com/vairavankolanchinathanvairavan-ux/edxso-secure-ai-studio

