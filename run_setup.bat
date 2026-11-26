@echo off
echo ========================================================
echo Setting up VS Code Environment for E-Commerce Analysis
echo ========================================================

:: 1. Create Python virtual environment if not present
if not exist "venv" (
    echo [1/3] Creating virtual environment (.venv)...
    python -m venv venv
) else (
    echo [1/3] Virtual environment already exists.
)

:: 2. Activate and install requirements
echo [2/3] Installing dependencies...
call venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt

:: 3. Run Pipeline to generate data, tables, and charts
echo [3/3] Executing Analysis Pipeline...
python analysis_pipeline.py

echo ========================================================
echo Setup complete! 
echo Open this directory in VS Code:
echo   code .
echo Select Python Interpreter: .\venv\Scripts\python.exe
echo ========================================================
pause
