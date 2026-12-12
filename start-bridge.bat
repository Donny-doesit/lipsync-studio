@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  py -3 -m venv .venv
  if errorlevel 1 goto fail
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto fail
".venv\Scripts\python.exe" bridge.py %*
if errorlevel 1 goto fail
exit /b 0
:fail
echo Setup or microphone failed. Install Python 3.11 or 3.12 and check Windows microphone privacy settings.
pause
exit /b 1
