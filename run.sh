#!/bin/bash
# Helper script to run the sprinkler system with proper environment

cd "$(dirname "$0")"

# Activate virtual environment
source venv/bin/activate

# Run the system
python3 main.py "$@"


