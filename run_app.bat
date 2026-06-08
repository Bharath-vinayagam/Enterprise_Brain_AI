@echo off
echo.
echo ========================================
echo   Enterprise Brain AI - Launcher
echo ========================================
echo.
echo Starting the application...
echo.

cd /d "%~dp0"

streamlit run src\ui\streamlit_app_v2.py

pause
