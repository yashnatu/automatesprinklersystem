#!/bin/bash
# Helper script to test the sprinkler system

cd "$(dirname "$0")"

# Activate virtual environment
source venv/bin/activate

# Run tests
python3 main.py test


