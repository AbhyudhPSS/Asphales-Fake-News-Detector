#!/bin/bash
echo "Starting SATYA AI Backend API..."
source venv/bin/activate
uvicorn api:app --host 0.0.0.0 --port 8000
