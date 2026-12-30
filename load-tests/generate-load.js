import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 10 },
    { duration: '1m', target: 50 },
    { duration: '30s', target: 50 },
    { duration: '30s', target: 0 },
  ],
  thresholds: {
    http_req_failed: ['rate<0.05'],
    http_req_duration: ['p(95)<2000'],
  },
};

const BASE_URL = __ENV.BASE_URL || 'http://localhost:8002';

export default function () {
  const payload = JSON.stringify({
    prompt: `Load test synthetic prompt ${__VU}-${__ITER}`,
  });

  const params = {
    headers: { 'Content-Type': 'application/json', 'X-API-Key': __ENV.API_KEY || 'local-demo-key-change-before-deployment' },
  };

  const response = http.post(
    `${BASE_URL}/api/generate`,
    payload,
    params
  );

  check(response, {
    'job accepted or credit limit reached': (r) =>
      r.status === 202 || r.status === 402,
  });

  sleep(1);
}
