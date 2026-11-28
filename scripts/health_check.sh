#!/bin/bash

URL="${1:-http://localhost:8000/health}"
RETRIES="${2:-5}"
DELAY="${3:-2}"

for ((i=1; i<=RETRIES; i++))
do
    if curl -fsS "$URL" > /dev/null; then
        echo "Healthy"
        exit 0
    fi

    sleep "$DELAY"
done

echo "UNHEALTHY"
exit 1
