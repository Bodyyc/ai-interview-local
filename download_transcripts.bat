@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  py -3 -m venv .venv
  if errorlevel 1 (
    python -m venv .venv
    if errorlevel 1 goto failed
  )
)
".venv\Scripts\python.exe" -m pip install -r requirements-transcripts.txt
if errorlevel 1 goto failed
".venv\Scripts\python.exe" fetch_transcripts.py
if errorlevel 1 goto failed
echo.
echo Check knowledge\transcripts\status.json for the download report.
echo Add the Coursera reading and any missing authorized material manually.
pause
exit /b 0
:failed
echo Setup or download failed. Check the error above. Python 3 is required.
pause
exit /b 1
