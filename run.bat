@echo off
setlocal
cd /d "%~dp0"

if exist "%~dp0.venv\Scripts\activate.bat" (
    call "%~dp0.venv\Scripts\activate.bat"
) else if exist "%~dp0..\.venv\Scripts\activate.bat" (
    call "%~dp0..\.venv\Scripts\activate.bat"
)

echo.
echo ========================================
echo          VOICEGUARD EVALUATION
echo ========================================
echo.

echo [1/2] Running automated tests...
python -m pytest -q
if errorlevel 1 exit /b 1

echo.
echo [2/2] Running sample API evaluation...
python run_demo.py
if errorlevel 1 exit /b 1

echo.
echo ========================================
echo       EVALUATION COMPLETED
echo ========================================