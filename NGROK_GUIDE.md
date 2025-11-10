# Panduan Lengkap Menggunakan Ngrok untuk Waste Detection

## 🎯 Keuntungan Pakai Ngrok
- ✅ HTTPS otomatis (kamera pasti jalan!)
- ✅ Bisa diakses dari mana saja (tidak harus WiFi yang sama)
- ✅ Tidak perlu buat SSL certificate
- ✅ Tidak ada warning "Not Secure"

---

## 📦 Setup Ngrok (Sekali Aja)

### 1. Install Ngrok
Download dari: https://ngrok.com/download

Atau pakai chocolatey (Windows):
```powershell
choco install ngrok
```

### 2. Daftar Account (Gratis)
- Daftar di: https://dashboard.ngrok.com/signup
- Login dan copy authtoken

### 3. Setup Authtoken
```powershell
ngrok config add-authtoken YOUR_AUTHTOKEN_HERE
```

---

## 🚀 Cara Menggunakan

### METODE 1: Otomatis (Recommended)
```powershell
# Jalankan script ini (server + ngrok sekaligus)
.\start_ngrok.ps1
```

### METODE 2: Manual (2 Terminal)

**Terminal 1 - Jalankan Server:**
```powershell
.\.venv\Scripts\python.exe scripts\infer_server_ngrok.py
```

**Terminal 2 - Jalankan Ngrok:**
```powershell
ngrok http 8000
```

---

## 📱 Cara Akses dari HP

1. **Lihat output ngrok**, cari baris seperti ini:
   ```
   Forwarding   https://abc123.ngrok-free.app -> http://localhost:8000
   ```

2. **Copy URL HTTPS** (contoh: `https://abc123.ngrok-free.app`)

3. **Buka di browser HP**

4. **Klik "Visit Site"** jika muncul warning ngrok (gratis tier)

5. **Izinkan akses kamera** saat diminta

6. **Mulai deteksi!** 🎉

---

## 🔍 Troubleshooting

### Error: "ngrok command not found"
**Solusi:** Install ngrok dulu (lihat Setup di atas)

### Error: "authentication required"
**Solusi:** Setup authtoken dulu dengan `ngrok config add-authtoken YOUR_TOKEN`

### Kamera tidak muncul
**Solusi:** 
- Pastikan pakai URL HTTPS dari ngrok (bukan http://localhost)
- Refresh halaman
- Cek permission kamera di browser

### Ngrok free tier limited
**Solusi:** 
- Gratis tier ngrok ada batas request/menit
- Upgrade ke paid plan untuk unlimited
- Atau pakai alternatif: LocalTunnel, Serveo

---

## 💡 Tips

1. **Setiap restart ngrok**, URL akan berubah (gratis tier)
   - Paid plan bisa dapat fixed domain

2. **Ngrok Dashboard**: https://dashboard.ngrok.com
   - Bisa lihat traffic, request, logs

3. **Stop server**: Ctrl+C di terminal

4. **Share ke teman**: Kasih URL ngrok ke siapa aja untuk demo!

---

## 🆚 Perbandingan: Local IP vs Ngrok

| Fitur | Local IP | Ngrok |
|-------|----------|-------|
| HTTPS | ❌ (perlu setup SSL) | ✅ (otomatis) |
| Akses Public | ❌ (hanya WiFi sama) | ✅ (dari mana aja) |
| Setup | Medium | Easy |
| Kamera Mobile | ⚠️ (butuh bypass warning) | ✅ (langsung jalan) |
| Permanent URL | ✅ | ❌ (gratis), ✅ (paid) |

---

## 📞 Butuh Bantuan?

Lihat dokumentasi lengkap:
- Ngrok: https://ngrok.com/docs
- FastAPI: https://fastapi.tiangolo.com
- YOLOv8: https://docs.ultralytics.com
