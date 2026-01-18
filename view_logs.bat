@echo off
echo Log Viewer
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Run the log viewer
python view_logs.py

echo.
echo Log viewing session ended.
pause