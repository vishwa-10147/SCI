@echo off
rem Change to the dashboard folder
cd /d "%~dp0"

rem Activate the repository virtual environment
if exist "..\.venv\Scripts\Activate.bat" (
    call "..\.venv\Scripts\Activate.bat"
) else (
    echo Virtual environment not found at ..\.venv\Scripts\Activate.bat
    pause
    exit /b 1
)

rem Launch Streamlit app
streamlit run app.py

if errorlevel 1 pause
