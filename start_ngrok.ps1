# Script untuk menjalankan server dengan Ngrok
# Ngrok akan otomatis memberikan HTTPS sehingga kamera bisa streaming

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  🚀 WASTE DETECTION - NGROK MODE" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Cek apakah ngrok sudah terinstall
$ngrokPath = Get-Command ngrok -ErrorAction SilentlyContinue
if (-not $ngrokPath) {
    Write-Host "❌ Ngrok tidak ditemukan!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Silakan install ngrok terlebih dahulu:" -ForegroundColor Yellow
    Write-Host "  1. Download dari: https://ngrok.com/download" -ForegroundColor White
    Write-Host "  2. Atau install via chocolatey: choco install ngrok" -ForegroundColor White
    Write-Host "  3. Daftar gratis di ngrok.com untuk dapat authtoken" -ForegroundColor White
    Write-Host "  4. Setup authtoken: ngrok config add-authtoken YOUR_TOKEN" -ForegroundColor White
    Write-Host ""
    exit 1
}

Write-Host "✅ Ngrok terdeteksi: $($ngrokPath.Source)" -ForegroundColor Green
Write-Host ""

# Jalankan server di background
Write-Host "📡 Memulai FastAPI server..." -ForegroundColor Cyan
$serverProcess = Start-Process -FilePath ".\.venv\Scripts\python.exe" `
                               -ArgumentList "scripts\infer_server_ngrok.py" `
                               -PassThru `
                               -WindowStyle Normal

Write-Host "✅ Server berjalan di http://localhost:8000" -ForegroundColor Green
Write-Host ""

# Tunggu sebentar agar server siap
Write-Host "⏳ Menunggu server siap..." -ForegroundColor Yellow
Start-Sleep -Seconds 3

# Jalankan ngrok
Write-Host "🌐 Memulai Ngrok tunnel..." -ForegroundColor Cyan
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  NGROK AKAN MEMBERIKAN URL HTTPS" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "📱 Cara menggunakan:" -ForegroundColor Yellow
Write-Host "   1. Lihat URL HTTPS di bawah (contoh: https://abc123.ngrok-free.app)" -ForegroundColor White
Write-Host "   2. Buka URL tersebut di browser HP" -ForegroundColor White
Write-Host "   3. Klik 'Visit Site' jika ada warning ngrok" -ForegroundColor White
Write-Host "   4. Izinkan akses kamera saat diminta" -ForegroundColor White
Write-Host "   5. Mulai deteksi sampah real-time!" -ForegroundColor White
Write-Host ""
Write-Host "⚠️  Tekan Ctrl+C untuk stop server & ngrok" -ForegroundColor Red
Write-Host ""

# Jalankan ngrok
try {
    ngrok http 8000
} finally {
    # Cleanup: stop server saat ngrok di-stop
    Write-Host ""
    Write-Host "🛑 Stopping server..." -ForegroundColor Yellow
    Stop-Process -Id $serverProcess.Id -Force -ErrorAction SilentlyContinue
    Write-Host "✅ Server stopped" -ForegroundColor Green
}
