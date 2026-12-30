# EDXSO Load Test Report

## Test Environment
- Deployment: Docker Compose
- API: FastAPI
- Load tool: Grafana k6
- Endpoint: GET /api/health
- Maximum configured VUs: 50
- Test duration: 50 seconds

## Actual Results

| Metric | Result |
|---|---:|
| Total requests | 1,210 |
| Throughput | 24.018792 req/s |
| Average latency | 3.46 ms |
| Median latency | 2.52 ms |
| p90 latency | 5.48 ms |
| p95 latency | 6.73 ms |
| Maximum latency | 76.12 ms |
| Failed requests | 0 |
| Successful checks | 1,210 / 1,210 |
| Maximum VUs | 50 |

## Thresholds
- p95 latency < 2,000 ms: PASSED
- HTTP failure rate < 1%: PASSED

## Conclusion
The API health endpoint handled the configured 50-VU test
with zero failed requests and a measured p95 latency of 6.73 ms.

Limitation: This test measures the health endpoint only.
It does not establish generation-job throughput, worker capacity,
or production performance.
