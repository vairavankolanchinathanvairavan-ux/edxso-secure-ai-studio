#!/bin/sh
set -eu

echo "Rolling back EDXSO services..."

docker compose down

echo "Services stopped."
echo "PostgreSQL data volume is preserved."
