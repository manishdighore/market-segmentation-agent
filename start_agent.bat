@echo off
echo ============================================================
echo  Healthcare Market Segmentation AI Agent
echo ============================================================
echo.

:: ── Optional: OpenAI ────────────────────────────────────────
:: Uncomment and paste in your OpenAI API key:
:: set OPENAI_API_KEY=sk-...your-key-here...
:: set OPENAI_MODEL=gpt-4o

:: ── Start backend in new window ─────────────────────────────
echo Starting backend on http://localhost:8000 ...
start "Unilabs Agent — Backend" cmd /k "cd /d "%~dp0backend" && call venv\Scripts\activate.bat && python main.py"

:: Wait a moment for backend to initialise
timeout /t 3 /nobreak >nul

:: ── Start frontend in new window ────────────────────────────
echo Starting frontend on http://localhost:5173 ...
start "Unilabs Agent — Frontend" cmd /k "cd /d "%~dp0frontend" && npm run dev"

:: Wait for Vite to start
timeout /t 4 /nobreak >nul

:: ── Open browser ────────────────────────────────────────────
echo Opening browser...
start "" "http://localhost:5173"

echo.
echo ============================================================
echo  Agent running!
echo   Frontend : http://localhost:5173
echo   Backend  : http://localhost:8000
echo   API docs : http://localhost:8000/docs
echo ============================================================
echo  Close the two terminal windows to stop.
echo ============================================================
