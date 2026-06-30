@echo off
REM Local AI Chat Platform - Quick Start Script for Windows

setlocal enabledelayedexpansion

echo.
echo 🚀 Local AI Chat Platform - Quick Start
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    echo    Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ Python found: %PYTHON_VERSION%

REM Check if Ollama is running
echo.
echo Checking Ollama status...
curl -s http://localhost:11434/api/tags >nul 2>&1
if errorlevel 1 (
    echo ⚠ Ollama is not running
    echo   Please start Ollama with: ollama serve
    echo   And load a model with: ollama pull mistral
    echo.
    set /p continue="Continue anyway? (y/n): "
    if /i not "!continue!"=="y" (
        exit /b 1
    )
) else (
    echo ✓ Ollama is running
)

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo.
    echo Creating virtual environment...
    python -m venv venv
    echo ✓ Virtual environment created
)

REM Activate virtual environment
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo.
echo Installing Python dependencies...
pip install -q -r requirements.txt
echo ✓ Dependencies installed

REM Initialize database
echo.
echo Initializing database...
python -c "from app import init_db; init_db(); print('✓ Database initialized')"

REM Start the application
echo.
echo ========================================
echo ✓ Setup complete!
echo ========================================
echo.
echo 🌐 Starting application...
echo    URL: http://localhost:8000
echo    Press Ctrl+C to stop
echo.

python app.py

pause
