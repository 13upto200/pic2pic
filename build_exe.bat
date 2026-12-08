@echo off
setlocal
cd /d "%~dp0"

set "PROJECT_ROOT=%CD%"
set "BUILD_ROOT=%TEMP%\pic2pic_build"
set "BUILD_PY=python"
set "ICON=%PROJECT_ROOT%\pic2pic.ico"

if not exist "%BUILD_ROOT%" mkdir "%BUILD_ROOT%"

"%BUILD_PY%" -m PyInstaller --noconfirm --clean --windowed --onefile ^
  --name pic2pic --icon "%ICON%" ^
  --add-data "%ICON%;." ^
  --distpath "%BUILD_ROOT%\dist" --workpath "%BUILD_ROOT%\build" --specpath "%BUILD_ROOT%" ^
  "%PROJECT_ROOT%\pic2pic.py"
if errorlevel 1 exit /b 1

if not exist "dist" mkdir "dist"
copy /Y "%BUILD_ROOT%\dist\pic2pic.exe" "%PROJECT_ROOT%\dist\pic2pic.exe" >nul
copy /Y "%BUILD_ROOT%\dist\pic2pic.exe" "%PROJECT_ROOT%\pic2pic.exe" >nul

echo [OK] pic2pic.exe gebaut und nach dist\pic2pic.exe sowie pic2pic.exe kopiert.
endlocal
