#!/bin/bash

# Discord Contribution Bot - Quick Start Script

echo "=================================================="
echo "  Discord Contribution Bot - Quick Setup"
echo "=================================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.11 or higher."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from example..."
    if [ -f .env.example ]; then
        cp .env.example .env
        echo "✅ Created .env file. Please edit it with your credentials."
        echo ""
        echo "Required configuration:"
        echo "  1. DISCORD_TOKEN - Get from Discord Developer Portal"
        echo "  2. GITHUB_REPO - Your repository URL"
        echo "  3. DISCORD_CHANNEL_ID - Channel for notifications (optional)"
        echo ""
        echo "Edit .env file now? (y/n)"
        read -r response
        if [[ "$response" == "y" ]]; then
            ${EDITOR:-nano} .env
        else
            echo "⚠️  Remember to edit .env before running the bot!"
        fi
    else
        echo "❌ .env.example not found!"
        exit 1
    fi
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt --quiet

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo ""
echo "=================================================="
echo "  Setup Complete!"
echo "=================================================="
echo ""
echo "To start the bot, run:"
echo "  source venv/bin/activate"
echo "  python3 main.py"
echo ""
echo "Or simply run: ./start.sh"
echo ""
