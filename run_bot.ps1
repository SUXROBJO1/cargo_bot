# PowerShell wrapper - Run bot with system Python (packages in system site-packages)
Set-Location "C:\Users\User\Desktop\cargo_bot"

if (!(Test-Path "logs")) { New-Item -ItemType Directory -Path "logs" -Force | Out-Null }

$logOut = "$(Get-Location)\logs\out.log"
$logErr = "$(Get-Location)\logs\err.log"

Add-Content -Path $logOut -Value "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] Bot starting via PowerShell..." -Force

# Run with system Python - packages are in C:\Users\User\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages
& "C:\Users\User\AppData\Local\Python\pythoncore-3.14-64\python.exe" "$(Get-Location)\bot.py" >> $logOut 2>> $logErr

Add-Content -Path $logOut -Value "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] Bot exited with code $LASTEXITCODE"
