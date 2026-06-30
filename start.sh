#!/bin/bash

# Local AI Chat Platform - Quick Start Script
# This script sets up and runs the application

set -e

echo "🚀 Local AI Chat Platform - Quick Start"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Check if Ollama is running
echo ""
echo "Checking Ollama status..."
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "✓ Ollama is running"
    MODELS=$(curl -s http://localhost:11434/api/tags | grep -o '"name":"[^"]*' | cut -d'"' -f4 | head -5)
    echo "  Available models: $MODELS"
else
    echo "⚠ Ollama is not running"
    echo "  Please start Ollama with: ollama serve"
    echo "  And load a model with: ollama pull mistral"
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo ""
echo "Installing Python dependencies..."
pip install -q -r requirements.txt
echo "✓ Dependencies installed"

# Initialize database
echo ""
echo "Initializing database..."
python3 -c "from app import init_db; init_db(); print('✓ Database initialized')"

# Start the application
echo ""
echo "========================================"
echo "✓ Setup complete!"
echo "========================================"
echo ""
echo "🌐 Starting application..."
echo "   URL: http://localhost:8000"
echo "   Press Ctrl+C to stop"
echo ""

python3 app.py
