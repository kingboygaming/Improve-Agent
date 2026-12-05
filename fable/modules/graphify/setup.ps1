param([string]$Python='python')
$ErrorActionPreference='Stop'
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Venv = Join-Path $Root '.venv'
if(!(Test-Path $Venv)){ & $Python -m venv $Venv }
$Py = Join-Path $Venv 'Scripts\python.exe'
& $Py -m pip install --upgrade pip
& $Py -m pip install -r (Join-Path $Root 'requirements.txt')
Write-Host "Graphify runtime ready: $Py"
