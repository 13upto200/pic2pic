@echo off
cd /d "%~dp0"
if exist "dist\pic2pic.exe" (
    start "" "%~dp0dist\pic2pic.exe"
    exit /b 0
)
if exist "pic2pic.exe" (
    start "" "%~dp0pic2pic.exe"
    exit /b 0
)
python "pic2pic.py"
if errorlevel 1 pause
