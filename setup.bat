@echo off
echo Setting up Keylogger Project...
echo.

REM Create virtual environment
python -m venv venv
echo Created virtual environment.

REM Activate virtual environment and install dependencies
call venv\Scripts\activate.bat
pip install -r requirements.txt

echo.
echo Setup complete!
echo To run the keylogger, activate the virtual environment and run:
echo   venv\Scripts\activate
echo   python keylogger.py
echo.
pause