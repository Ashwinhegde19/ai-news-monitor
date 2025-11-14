#!/bin/bash

# AI News Monitor Setup Script
# This script sets up the AI News Monitoring system

set -e

echo "🤖 AI News Monitor Setup"
echo "========================"

# Check if Python 3.8+ is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✅ Python version: $PYTHON_VERSION"

# Create virtual environment
echo "📦 Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate
echo "✅ Virtual environment activated"

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📚 Installing requirements..."
pip install -r requirements.txt
echo "✅ Requirements installed"

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p data logs
echo "✅ Directories created"

# Set up configuration
echo "⚙️ Setting up configuration..."
if [ ! -f "config/.env" ]; then
    cat > config/.env << EOL
# Email Configuration
EMAIL_SENDER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
EMAIL_RECIPIENTS=recipient@example.com
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587

# Monitoring Configuration
MONITORING_INTERVAL_HOURS=1
KEYWORDS=GPT,Claude,LLaMA,LLM,large language model,OpenAI,Anthropic,Meta AI

# Logging Configuration
LOG_LEVEL=INFO
EOL
    echo "✅ Configuration template created at config/.env"
else
    echo "✅ Configuration already exists"
fi

# Test the installation
echo "🧪 Testing installation..."
python3 main.py test

echo ""
echo "🎉 Setup completed successfully!"
echo ""
echo "📝 Next steps:"
echo "1. Edit config/settings.py with your email configuration"
echo "2. Run 'python3 main.py test' to verify everything works"
echo "3. Run 'python3 main.py manual' for a test monitoring cycle"
echo "4. Run 'python3 main.py schedule' to start the monitoring service"
echo ""
echo "💡 Use 'python3 main.py --help' for available commands"