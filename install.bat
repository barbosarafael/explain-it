@echo off
rem Install explain-it on Windows. Double-click this file, or run: install.bat --shortcut "Ctrl+Shift+E"
setlocal
cd /d "%~dp0"
set "PY="
for %%P in ("py -3" "python" "python3") do if not defined PY (
  %%~P -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>&1 && set "PY=%%~P"
)
if not defined PY (
  echo explain-it needs Python 3.10 or newer.
  echo Install it from https://www.python.org/downloads/ and run this file again.
  goto :failed
)
%PY% -m explain_it.setup_windows %*
if errorlevel 1 goto :failed
if not defined CI pause
exit /b 0

:failed
echo.
echo The installation did not finish. The reason is above.
if not defined CI pause
exit /b 1
