@echo off
setlocal EnableExtensions
set "SCRIPT_DIR=%~dp0"
for %%I in ("%SCRIPT_DIR%..\..\..") do set "FABLE_ROOT=%%~fI"
set "INTERNAL_ENGINE=%FABLE_ROOT%\modules\graphify\engine\graphify"
set "ENGINE="
if defined GRAPHIFY_ENGINE (
  if exist "%GRAPHIFY_ENGINE%\__main__.py" (set "ENGINE=%GRAPHIFY_ENGINE%") else (
    echo GRAPHIFY_ENGINE is set but invalid: %GRAPHIFY_ENGINE%
    exit /b 2
  )
)
if not defined ENGINE if exist "%INTERNAL_ENGINE%\__main__.py" set "ENGINE=%INTERNAL_ENGINE%"
if not defined ENGINE (
  echo Graphify engine not found inside FABLE. Expected: %INTERNAL_ENGINE%
  exit /b 2
)
for %%I in ("%ENGINE%") do set "ENGINE=%%~fI"
set "PY="
if defined GRAPHIFY_PYTHON (
  if exist "%GRAPHIFY_PYTHON%" (set "PY=%GRAPHIFY_PYTHON%") else (
    echo GRAPHIFY_PYTHON is set but not found: %GRAPHIFY_PYTHON%
    exit /b 2
  )
)
if not defined PY if exist "%FABLE_ROOT%\modules\graphify\.venv\Scripts\python.exe" set "PY=%FABLE_ROOT%\modules\graphify\.venv\Scripts\python.exe"
if not defined PY set "PY=python"
for %%I in ("%ENGINE%\..") do set "PYTHONPATH=%%~fI"
"%PY%" -m graphify %*
exit /b %ERRORLEVEL%
