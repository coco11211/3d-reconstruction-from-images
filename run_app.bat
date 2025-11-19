@echo off
REM Quick launcher for 3D Reconstruction Studio (Development)

echo Starting 3D Reconstruction Studio...
echo.

REM Check for virtual environment
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
)

REM Run the application
python src/main.py

if errorlevel 1 (
    echo.
    echo Error: Application failed to start
    echo Make sure dependencies are installed: pip install -r requirements.txt
    pause
)
