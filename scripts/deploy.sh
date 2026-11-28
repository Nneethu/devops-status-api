#!/bin/bash

echo "Starting deployment..."

if ./scripts/health_check.sh; then
    echo "Deployment successful!"
    exit 0
else
    echo "Deployment failed!"
    exit 1
fi
