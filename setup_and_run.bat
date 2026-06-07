@echo off
echo ============================================================
echo  Healthcare Market Segmentation AI Agent — Setup
echo ============================================================
echo.

:: ── Backend setup ───────────────────────────────────────────
echo [1/4] Creating Python virtual environment...
cd /d "%~dp0backend"
python -m venv venv
if errorlevel 1 (
    echo ERROR: Python not found. Install Python 3.11+ from python.org
    pause & exit /b 1
)

echo [2/4] Installing backend dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo ERROR: pip install failed.
    pause & exit /b 1
)
echo Backend dependencies installed OK.

:: ── Frontend setup ──────────────────────────────────────────
echo [3/4] Installing frontend dependencies...
cd /d "%~dp0frontend"
call npm install --silent
if errorlevel 1 (
    echo ERROR: npm install failed. Install Node.js 20+ from nodejs.org
    pause & exit /b 1
)
echo Frontend dependencies installed OK.

echo.
echo [4/4] Setup complete!
echo.
echo ============================================================
echo  Now run:  start_agent.bat
echo ============================================================
pause
