#!/bin/bash

# Discord Contribution Bot - Start Script

echo "🚀 Starting Discord Contribution Bot..."
echo ""

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Run the bot
python3 main.py
