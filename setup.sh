#!/bin/bash
# Setup script for local development environment

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR" || exit 1

# Check if the .venv directory exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

source .venv/bin/activate

read -p "Do you want to install the full development environment? (y/n): "
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Installing full development environment..."
    python -m pip install -r requirements.dev.lg.txt
else
    echo "Installing minimal development environment..."
    python -m pip install -r requirements.dev.txt
fi

echo "Setup complete."
echo "Get started in 3 easy steps:"
echo "1. Activate the virtual environment:"
echo "   source .venv/bin/activate"
echo "2. Create your development space:"
echo "   python3 create_space.py YOUR_USERNAME YOUR_SPACE_NAME"
echo "3. Launch your space locally:"
echo "   python3 spaces/YOUR_USERNAME/YOUR_SPACE_NAME"