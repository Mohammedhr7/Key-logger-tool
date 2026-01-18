@echo off
echo Starting Keylogger...
echo.

echo Select which keylogger to run:
echo 1. Basic Keylogger
echo 2. Advanced Keylogger
set /p choice="Enter your choice (1 or 2): "

echo Note: Using system Python to avoid file access issues

if "%choice%"=="1" (
    echo Starting Basic Keylogger...
    python -c "exec(open('direct_keylogger.py').read())"
) else if "%choice%"=="2" (
    echo Starting Advanced Keylogger...
    python -c "exec(open('advanced_keylogger.py').read())"
) else (
    echo Invalid choice. Starting Basic Keylogger by default...
    python -c "exec(open('direct_keylogger.py').read())"
)

echo.
echo Keylogger session ended.
pause