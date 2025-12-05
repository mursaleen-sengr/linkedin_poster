#!/bin/bash
# Simple startup script for LinkedIn Post Generator

echo "LinkedIn Post Generator - Starting..."

# Check if .env exists
if [ ! -f .env ]; then
    echo "Warning: .env file not found"
    echo "Creating .env from template..."
    cp .env.example .env
    echo "Please edit .env and add your OPENROUTER_API_KEY"
    echo ""
fi

# Run tests
echo "Running functionality tests..."
uv run python test.py
echo ""

# Start Streamlit app
echo "Starting application with enhanced UI..."
echo "Open http://localhost:8501 in your browser"
echo "Features: Modern interface, comprehensive posts, technical focus"
echo ""
uv run streamlit run main.py