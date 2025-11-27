#!/bin/bash
set -e

# Wait for database if needed (optional, but good practice)
# You can add database readiness checks here if necessary

# Run the application based on environment
if [ "$ENV" = "development" ]; then
    echo "Starting in development mode with reload..."
    exec uv run uvicorn api.asgi:application --host 0.0.0.0 --port 8000 --reload --reload-include '*.py' --reload-include '*.html'
else
    echo "Starting in production mode..."
    exec uv run uvicorn api.asgi:application --host 0.0.0.0 --port 8000
fi
