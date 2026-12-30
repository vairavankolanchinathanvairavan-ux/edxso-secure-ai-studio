#!/bin/sh
set -eu

echo "Checking Docker..."
docker --version
docker compose version

echo "Checking environment configuration..."
if [ ! -f .env ]; then
    echo "Missing .env file. Copy .env.example and configure it."
    exit 1
fi

echo "Checking Compose configuration..."
docker compose config --quiet

echo "Setup checks passed."
