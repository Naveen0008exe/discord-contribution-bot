@echo off
REM Discord Contribution Bot - Quick Setup Script for Windows

echo ==================================================
echo   Discord Contribution Bot - Quick Setup
echo ==================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.11 or higher from python.org
    pause
    exit /b 1
)

echo Python found
python --version
echo.

REM Check if .env exists
if not exist .env (
    echo WARNING: .env file not found
    if exist .env.example (
        echo Creating .env from example...
        copy .env.example .env
        echo.
        echo Created .env file. Please edit it with your credentials:
        echo   1. DISCORD_TOKEN - Get from Discord Developer Portal
        echo   2. GITHUB_REPO - Your repository URL
        echo   3. DISCORD_CHANNEL_ID - Channel for notifications (optional)
        echo.
        notepad .env
    ) else (
        echo ERROR: .env.example not found!
        pause
        exit /b 1
    )
)

REM Create virtual environment if it doesn't exist
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt --quiet

if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo Dependencies installed successfully
echo.
echo ==================================================
echo   Setup Complete!
echo ==================================================
echo.
echo To start the bot, run: start.bat
echo.
pause
