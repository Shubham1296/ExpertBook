#!/bin/bash

# Quick start script for CLI interface (Linux/Mac)

echo "=========================================="
echo "Starting Expert Book CLI Interface"
echo "=========================================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found!"
    echo "Please run setup.sh first:"
    echo "  bash setup.sh"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

python cli_interface.py
