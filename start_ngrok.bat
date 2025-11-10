@echo off
echo ========================================
echo   WASTE DETECTION - NGROK MODE
echo ========================================
echo.

REM Check if ngrok is installed
where ngrok >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Ngrok tidak ditemukan!
    echo.
    echo Silakan install ngrok terlebih dahulu:
    echo   1. Download dari: https://ngrok.com/download
    echo   2. Atau install via chocolatey: choco install ngrok
    echo   3. Setup authtoken: ngrok config add-authtoken YOUR_TOKEN
    echo.
    pause
    exit /b 1
)

echo [OK] Ngrok terdeteksi
echo.

REM Start server in background
echo [INFO] Memulai FastAPI server...
start "Waste Detection Server" .\.venv\Scripts\python.exe scripts\infer_server_ngrok.py

REM Wait for server to start
echo [INFO] Menunggu server siap...
timeout /t 3 /nobreak >nul

REM Start ngrok
echo.
echo ========================================
echo   NGROK AKAN MEMBERIKAN URL HTTPS
echo ========================================
echo.
echo Cara menggunakan:
echo   1. Lihat URL HTTPS di bawah (contoh: https://abc123.ngrok-free.app)
echo   2. Buka URL tersebut di browser HP
echo   3. Klik 'Visit Site' jika ada warning ngrok
echo   4. Izinkan akses kamera saat diminta
echo   5. Mulai deteksi sampah real-time!
echo.
echo [!] Tekan Ctrl+C untuk stop
echo.

ngrok http 8000

REM Cleanup when ngrok exits
taskkill /FI "WINDOWTITLE eq Waste Detection Server*" /F >nul 2>nul
echo.
echo [INFO] Server stopped
pause
