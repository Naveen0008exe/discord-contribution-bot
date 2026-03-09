@echo off
REM Discord Contribution Bot - Start Script for Windows

echo Starting Discord Contribution Bot...
echo.

REM Activate virtual environment if it exists
if exist venv\Scripts\activate.bat (
    call venv\Scripts\activate.bat
)

REM Run the bot
python main.py

pause
