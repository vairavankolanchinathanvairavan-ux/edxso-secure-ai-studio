#!/bin/sh
set -eu

echo "Starting EDXSO Secure AI Studio deployment..."

docker compose config --quiet
docker compose build
docker compose up -d

echo "Deployment started."
echo "API: http://localhost:8002"
echo "Prometheus: http://localhost:9090"
echo "Grafana: http://localhost:3000"
