@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONUTF8=1
set PY=
py -3 --version >nul 2>&1 && set PY=py -3
if not defined PY python --version >nul 2>&1 && set PY=python
if not defined PY goto nopy
%PY% -c "import playwright,imageio_ffmpeg" >nul 2>&1
if errorlevel 1 %PY% -m pip install --user playwright imageio-ffmpeg
%PY% cap.py render --jobs 3
if errorlevel 1 (echo [!] Not finished. Double-click this file again to continue.) else (echo [OK] Done.)
pause
exit /b
:nopy
echo [!] Python not found on this PC. Please tell Claude.
pause
