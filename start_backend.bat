@echo off
title JS Basics Academy - Backend Server
cd /d "%~dp0"

if not exist ".\backend\venv\Scripts\python.exe" (
    echo ERROR: The backend virtual environment was not found.
    echo Follow the setup steps in README.md before running this script.
    exit /b 1
)

if not exist ".\backend\.env" (
    echo ERROR: backend\.env was not found.
    echo Copy backend\.env.example to backend\.env and configure it as described in README.md.
    exit /b 1
)

echo ========================================================
echo  Starting FastAPI Backend (PostgreSQL + JWT Auth)
echo  API URL: http://127.0.0.1:8000
echo  Interactive Docs: http://127.0.0.1:8000/docs
echo ========================================================
.\backend\venv\Scripts\python.exe -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
pause
