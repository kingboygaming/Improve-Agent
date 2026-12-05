param([Parameter(ValueFromRemainingArguments=$true)][string[]]$Args)
$ErrorActionPreference = 'Stop'
# Default engine = FABLE internal vendored engine
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$FableRoot = Resolve-Path (Join-Path $ScriptDir '..\..\..')
$InternalEngine = Join-Path $FableRoot 'modules\graphify\engine\graphify'
$Candidates = @()
if ($env:GRAPHIFY_ENGINE) {
  $p = $env:GRAPHIFY_ENGINE
  try { $p = [System.IO.Path]::GetFullPath($p) } catch {}
  if (Test-Path (Join-Path $p '__main__.py')) { $Engine = $p } else { Write-Error "GRAPHIFY_ENGINE is set but invalid: $env:GRAPHIFY_ENGINE"; exit 2 }
} else {
  $Candidates += $InternalEngine
  $Candidates += (Join-Path $FableRoot 'modules\graphify\engine')
  $Engine = $null
  foreach ($c in $Candidates) {
    if (-not $c) { continue }
    try { $p = [System.IO.Path]::GetFullPath($c) } catch { continue }
    if (Test-Path (Join-Path $p '__main__.py')) { $Engine = $p; break }
  }
}
if (-not $Engine) { Write-Error "Graphify engine not found inside FABLE. Expected: $InternalEngine"; exit 2 }
if ($env:GRAPHIFY_PYTHON) {
  $Py = $env:GRAPHIFY_PYTHON
  if (-not (Test-Path $Py)) { Write-Error "GRAPHIFY_PYTHON is set but not found: $Py"; exit 2 }
} else {
  $venvPy = Join-Path $FableRoot 'modules\graphify\.venv\Scripts\python.exe'
  if (Test-Path $venvPy) { $Py = (Resolve-Path $venvPy).Path } else { $Py = 'python' }
}
$env:PYTHONPATH = (Split-Path $Engine -Parent)
& $Py -m graphify @Args
exit $LASTEXITCODE
