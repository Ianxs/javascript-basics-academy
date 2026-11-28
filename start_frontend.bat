@echo off
title JS Basics Academy - Frontend Server
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
    echo ERROR: Python was not found on PATH.
    echo Install Python 3 and follow the setup steps in README.md.
    exit /b 1
)

echo ========================================================
echo  Starting Frontend Web Server (ES Modules)
echo  Website URL: http://localhost:8080
echo ========================================================
python frontend_server.py
pause
