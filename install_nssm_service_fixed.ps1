<#
install_nssm_service_fixed.ps1
Automates: venv creation, pip install, .env creation, NSSM install (choco or download), service install and start.
Run as Administrator in PowerShell.
Usage (elevated PowerShell):
  Set-ExecutionPolicy RemoteSigned -Scope Process -Force
  cd "C:\Users\User\Desktop\cargo_bot"
  .\install_nssm_service_fixed.ps1
#>

Set-StrictMode -Version Latest

Param(
    [string]$ServiceName = 'CargoBot',
    [string]$PythonExePath = '',
    [string]$BotToken = '',
    [switch]$NonInteractive,
    [switch]$UseTaskScheduler,
    [string]$TaskUser = '',
    [string]$TaskPassword = '',
    [string]$TaskPasswordFile = ''
)

# Check admin
$principal = New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())
if (-not $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Write-Error "Please run this script as Administrator. Exiting."
    exit 1
}

$ProjectDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
if (-not $ProjectDir) { $ProjectDir = Get-Location }
$ProjectDir = (Resolve-Path -Path $ProjectDir).Path
Write-Output "Project directory: $ProjectDir"

$venvPath = Join-Path $ProjectDir 'venv'
$defaultPythonExe = Join-Path $venvPath 'Scripts\python.exe'

# Determine python executable to use
if ([string]::IsNullOrWhiteSpace($PythonExePath)) {
    $pythonExe = $defaultPythonExe
    $usingVenv = $true
} else {
    $pythonExe = (Resolve-Path -Path $PythonExePath -ErrorAction SilentlyContinue).Path
    if (-not $pythonExe) {
        Write-Error "Provided PythonExePath does not exist: $PythonExePath"
        exit 1
    }
    $usingVenv = $false
}

# 1) Create venv if using venv and missing
if ($usingVenv) {
    if (-not (Test-Path $pythonExe)) {
        Write-Output "Creating virtualenv..."
        python -m venv $venvPath
        if (-not (Test-Path $pythonExe)) {
            Write-Error "Failed to create venv or python not found in PATH. Provide -PythonExePath or install Python."
            exit 1
        }
    } else {
        Write-Output "Virtualenv already exists."
    }
}

# 2) Upgrade pip and install requirements (if exists)
& $pythonExe -m pip install --upgrade pip setuptools wheel | Out-Null
$req = Join-Path $ProjectDir 'requirements.txt'
if (Test-Path $req) {
    Write-Output "Installing requirements from requirements.txt..."
    & $pythonExe -m pip install -r $req
} else {
    Write-Output "No requirements.txt found; skipping pip install."
}

# 3) Create .env if missing (use provided token or prompt unless NonInteractive)
$envFile = Join-Path $ProjectDir '.env'
if (-not (Test-Path $envFile)) {
    if (-not [string]::IsNullOrWhiteSpace($BotToken)) {
        "BOT_TOKEN=$BotToken" | Out-File -FilePath $envFile -Encoding UTF8
        Write-Output ".env created from provided token."
    } elseif ($NonInteractive) {
        Write-Error ".env not found and script running non-interactive. Provide -BotToken or create .env manually. Exiting."
        exit 1
    } else {
        $token = Read-Host -Prompt "Enter your BOT_TOKEN (will be saved to .env)"
        if ([string]::IsNullOrWhiteSpace($token)) {
            Write-Error "Empty token provided. Create .env with BOT_TOKEN manually and re-run the script. Exiting."
            exit 1
        }
        "BOT_TOKEN=$token" | Out-File -FilePath $envFile -Encoding UTF8
        Write-Output ".env created."
    }
} else {
    Write-Output ".env already exists; leaving it unchanged."
}

# 4) Create logs folder
$logs = Join-Path $ProjectDir 'logs'
New-Item -Path $logs -ItemType Directory -Force | Out-Null

# 5) Ensure NSSM present
function Get-NssmExecutable {
    $cmd = Get-Command nssm -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    return $null
}

$nssmExe = Get-NssmExecutable
if (-not $nssmExe) {
    Write-Output "nssm not found in PATH. Trying to install via Chocolatey..."
    if (Get-Command choco -ErrorAction SilentlyContinue) {
        choco install nssm -y
        Start-Sleep -Seconds 2
        $nssmExe = Get-NssmExecutable
    }
}

if (-not $UseTaskScheduler) {
    if (-not $nssmExe -and -not $NonInteractive) {
        Write-Output "Chocolatey not available or install failed. Downloading nssm from official site..."
        $nssmUrl = 'https://nssm.cc/release/nssm-2.24.zip'
        $tmpZip = Join-Path $env:TEMP 'nssm.zip'
        try {
            Invoke-WebRequest -Uri $nssmUrl -OutFile $tmpZip -UseBasicParsing -ErrorAction Stop
            $extractPath = Join-Path $env:TEMP 'nssm_extracted'
            if (Test-Path $extractPath) { Remove-Item -Recurse -Force $extractPath }
            Expand-Archive -Path $tmpZip -DestinationPath $extractPath
            $found = Get-ChildItem -Path $extractPath -Filter nssm.exe -Recurse -ErrorAction SilentlyContinue | Where-Object { $_.Name -ieq 'nssm.exe' } | Select-Object -First 1
            if ($found) {
                Copy-Item -Path $found.FullName -Destination 'C:\Windows\System32\nssm.exe' -Force
                $nssmExe = 'nssm'
                Write-Output "nssm copied to C:\Windows\System32\nssm.exe"
            } else {
                Write-Error "Failed to find nssm.exe inside downloaded archive."
            }
        } catch {
            Write-Error "Failed to download or extract nssm: $($_)"
        } finally {
            Remove-Item -Force $tmpZip -ErrorAction SilentlyContinue
        }
    }

    if (-not (Get-Command nssm -ErrorAction SilentlyContinue)) {
        Write-Error "nssm is not available. Please install it manually and re-run the script."
        exit 1
    }

    # 6) Install service
    $botPy = Join-Path $ProjectDir 'bot.py'
    if (-not (Test-Path $botPy)) {
        Write-Error "bot.py not found in project directory: $botPy"
        exit 1
    }

    # If service exists, remove or update
    $svc = Get-Service -Name $ServiceName -ErrorAction SilentlyContinue
    if ($svc) {
        Write-Output "Service $ServiceName already exists. Attempting to stop and remove it before reinstalling..."
        & nssm stop $ServiceName | Out-Null
        & nssm remove $ServiceName confirm | Out-Null
    }

    Write-Output "Installing service $ServiceName..."
    & nssm install $ServiceName $pythonExe $botPy
    & nssm set $ServiceName AppDirectory $ProjectDir
    & nssm set $ServiceName AppStdout (Join-Path $logs 'out.log')
    & nssm set $ServiceName AppStderr (Join-Path $logs 'err.log')
    & nssm set $ServiceName AppRestartDelay 5000
    & nssm set $ServiceName Start SERVICE_AUTO_START

    # 7) Start service
    Write-Output "Starting service..."
    & nssm start $ServiceName
    Start-Sleep -Seconds 2
    Get-Service -Name $ServiceName | Format-Table -AutoSize

    Write-Output "Setup complete. Check logs in: $logs"
    Write-Output "If the service failed to start, view logs:"
    Write-Output "  $($logs)\out.log"
    Write-Output "  $($logs)\err.log"
} else {
    # Create wrapper cmd and scheduled task
    $wrapper = Join-Path $ProjectDir 'run_bot.cmd'
    if (-not (Test-Path $wrapper)) {
        Write-Output "Creating wrapper $wrapper"
        $cmdContent = "@echo off`ncd /d `"%~dp0`"`nif exist `"%~dp0venv\Scripts\python.exe`" (`n    `"%~dp0venv\Scripts\python.exe`" `"%~dp0bot.py`"`n) else (`n    python `"%~dp0bot.py`"`n)"
        $cmdContent | Out-File -FilePath $wrapper -Encoding ASCII
    } else {
        Write-Output "Wrapper already exists: $wrapper"
    }

    $taskName = "$ServiceName`_Task"
    Write-Output "Registering scheduled task: $taskName"

    $action = New-ScheduledTaskAction -Execute 'cmd.exe' -Argument "/c `"$wrapper`""
    $trigger = New-ScheduledTaskTrigger -AtStartup
    $settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -StartWhenAvailable -RestartInterval (New-TimeSpan -Seconds 10) -RestartCount 3

    if ([string]::IsNullOrWhiteSpace($TaskUser)) {
        # Register as SYSTEM (no password)
        $principal = New-ScheduledTaskPrincipal -UserId "NT AUTHORITY\SYSTEM" -RunLevel Highest
        $task = New-ScheduledTask -Action $action -Trigger $trigger -Principal $principal -Settings $settings
        try {
            Register-ScheduledTask -TaskName $taskName -InputObject $task -Force
            Write-Output "Scheduled task '$taskName' created (SYSTEM)."
        } catch {
            Write-Error "Failed to register scheduled task: $($_)"
            exit 1
        }
    } else {
        # Register under specified user. Ensure password available
        # Acquire secure password: plain, or from encrypted file (DPAPI), or prompt
        $secure = $null
        if (-not [string]::IsNullOrWhiteSpace($TaskPasswordFile)) {
            if (-not (Test-Path $TaskPasswordFile)) {
                Write-Error "TaskPasswordFile not found: $TaskPasswordFile"
                exit 1
            }
            try {
                $enc = Get-Content -Path $TaskPasswordFile -Raw
                $secure = ConvertTo-SecureString $enc
            } catch {
                Write-Error "Failed to read/convert TaskPasswordFile: $($_)"
                exit 1
            }
        } elseif (-not [string]::IsNullOrWhiteSpace($TaskPassword)) {
            # convert plain to SecureString
            $secure = ConvertTo-SecureString $TaskPassword -AsPlainText -Force
        } else {
            if ($NonInteractive) {
                Write-Error "TaskUser provided but no TaskPassword or TaskPasswordFile in non-interactive mode. Exiting."
                exit 1
            }
            $secure = Read-Host -Prompt "Enter password for $TaskUser" -AsSecureString
        }

        # Build PSCredential and register task with credential
        try {
            $cred = New-Object System.Management.Automation.PSCredential($TaskUser, $secure)
            Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Credential $cred -RunLevel Highest -Force -Settings $settings
            Write-Output "Scheduled task '$taskName' created for user $TaskUser."
        } catch {
            Write-Error "Failed to register scheduled task for user $TaskUser: $($_)"
            exit 1
        }
    }

    Write-Output "Setup complete. Task will run at startup. Wrapper: $wrapper"
    Write-Output "Check Task Scheduler or run: Get-ScheduledTask -TaskName $taskName"
}
