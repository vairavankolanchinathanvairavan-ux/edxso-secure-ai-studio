# EDXSO Secure AI Studio - Attack Surface Assessment

## 1. Scope

Target: Locally hosted EDXSO Secure AI Studio demo.

Testing is restricted to systems and accounts owned by this project.
Only synthetic data is used.

## 2. Attack Surface

| Component | Entry Point | Security Concern |
|---|---|---|
| FastAPI | /api/generate | Input validation, abuse |
| Job status | /api/jobs/{id} | Cross-user access |
| PostgreSQL | Database connection | Unauthorized access |
| Redis | Broker connection | Unauthorized task submission |
| Celery worker | Background jobs | Retry and task abuse |
| Frontend | Browser configuration | Exposed secrets |
| Docker | Container services | Excessive privileges |
| GitHub Actions | CI pipeline | Secret leakage |

## 3. Security Risks

| ID | Risk | Initial Severity | Mitigation |
|---|---|---|---|
| SEC-01 | Missing authentication | High | Add authentication |
| SEC-02 | Cross-user job access | High | Enforce ownership checks |
| SEC-03 | API abuse | Medium | Rate limiting |
| SEC-04 | Secret exposure | High | Environment secrets |
| SEC-05 | Dependency vulnerabilities | Medium | pip-audit |
| SEC-06 | Container vulnerabilities | Medium | Trivy scanning |
| SEC-07 | Database exposure | High | Private network |
| SEC-08 | Credit double deduction | High | Idempotency and transactions |

## 4. Security Validation Plan

- Inspect frontend bundles for credentials.
- Inspect browser network requests.
- Test invalid and oversized prompts.
- Test job access using different demo users.
- Verify database access restrictions.
- Scan dependencies and Docker images.
- Validate rate limiting.
- Review Git history for committed secrets.

## 5. Trust Boundaries

1. Browser to API: untrusted user input.
2. API to PostgreSQL: authenticated service connection.
3. API to Redis: internal queue connection.
4. Redis to Celery: background task execution.
5. GitHub Actions to deployment: controlled CI/CD boundary.

## 6. Evidence Register

Actual scan results, screenshots, request/response evidence, and retest outcomes must be added after testing.

No vulnerability is considered fixed until a retest confirms the result.
