#!/bin/bash
# Replit deployment script for AI News Monitor

echo "🚀 Deploying AI News Monitor to Replit..."

# Install dependencies
pip install -r requirements_minimal.txt

# Install additional dependencies for full functionality
pip install crewai crewai-tools arxiv schedule pandas

# Create necessary directories
mkdir -p data logs

echo "✅ Dependencies installed and directories created"

# Test the system
echo "🧪 Testing system before deployment..."
python3 demo.py

echo "🎯 Ready for deployment on Replit!"