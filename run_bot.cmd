@echo off
setlocal enabledelayedexpansion
cd /d "C:\Users\User\Desktop\cargo_bot"

set "LOG_OUT=%~dp0logs\out.log"
set "LOG_ERR=%~dp0logs\err.log"

if not exist "%~dp0logs" mkdir "%~dp0logs"

echo [%date% %time%] Bot starting (using system Python)... >> "!LOG_OUT!"

REM Use system Python directly - DO NOT activate venv
REM Packages are installed in system site-packages
"C:\Users\User\AppData\Local\Python\pythoncore-3.14-64\python.exe" "%~dp0bot.py" >> "!LOG_OUT!" 2>> "!LOG_ERR!"

echo [%date% %time%] Bot exited with code %ERRORLEVEL% >> "!LOG_OUT!"



