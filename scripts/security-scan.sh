#!/bin/sh

set -eu

echo "=== EDXSO Dependency Security Scan ==="

python -m pip install pip-audit

pip-audit -r requirements.txt

echo "=== Dependency scan completed ==="
