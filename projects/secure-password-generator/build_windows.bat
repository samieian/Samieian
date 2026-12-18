@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  echo Python Launcher was not found. Install Python first.
  pause
  exit /b 1
)
py -m pip install --upgrade pyinstaller
if errorlevel 1 (
  echo Failed to install PyInstaller.
  pause
  exit /b 1
)
py -m PyInstaller --noconfirm --clean --onefile --windowed --name SecurePass app.py
if errorlevel 1 (
  echo Build failed.
  pause
  exit /b 1
)
echo Build finished: dist\SecurePass.exe
explorer "dist"
pause
