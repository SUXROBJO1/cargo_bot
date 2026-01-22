@echo off
setlocal enabledelayedexpansion

cd /d "C:\Users\User\Desktop\cargo_bot"

set "PYTHON_EXE=C:\Users\User\AppData\Local\Python\pythoncore-3.14-64\python.exe"
set "LOG_OUT=C:\Users\User\Desktop\cargo_bot\logs\out.log"
set "LOG_ERR=C:\Users\User\Desktop\cargo_bot\logs\err.log"

if not exist "C:\Users\User\Desktop\cargo_bot\logs" mkdir "C:\Users\User\Desktop\cargo_bot\logs"

echo [%date% %time%] NSSM Service starting... >> "!LOG_OUT!"
echo Using Python: !PYTHON_EXE! >> "!LOG_OUT!"

if not exist "!PYTHON_EXE!" (
    echo ERROR: Python exe not found >> "!LOG_ERR!"
    exit /b 1
)

REM Run bot with absolute Python path
"!PYTHON_EXE!" "C:\Users\User\Desktop\cargo_bot\bot.py" >> "!LOG_OUT!" 2>> "!LOG_ERR!"

echo [%date% %time%] Bot exited with code %ERRORLEVEL% >> "!LOG_OUT!"
exit /b %ERRORLEVEL%
