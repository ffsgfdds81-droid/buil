@echo off
echo ================================================
echo Simple Browser - Android Build (WSL)
echo ================================================
echo.

echo Checking WSL...
wsl -l -v | findstr "Ubuntu" >nul
if errorlevel 1 (
    echo Ubuntu not found. Installing...
    wsl --install -d Ubuntu
    echo Please restart your computer and run this script again.
    pause
    exit /b 1
)

echo Starting build in WSL...
wsl -d Ubuntu -e bash -c "cd /mnt/c/Users/Sklad2/Downloads/simple_browser/android && pip install -r requirements.txt && buildozer android debug"

echo.
echo Build complete!
echo Check android/bin/ for the APK
pause
