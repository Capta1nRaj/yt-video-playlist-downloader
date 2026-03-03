@echo off
setlocal
echo ---------------------------------------------------
echo 🚀 YouTube Downloader - Windows Setup
echo ---------------------------------------------------

echo 🔹 Installing Python dependencies...
python -m pip install -r requirements.txt

echo.
echo 🔹 Checking for FFmpeg via winget...
winget install Gyan.FFmpeg --silent --accept-package-agreements --accept-source-agreements

echo.
echo ✅ Setup Finished! 
echo ℹ️  Note: If this is your first time installing FFmpeg, please 
echo    RESTART your terminal/PowerShell for it to work.
echo ---------------------------------------------------
pause
