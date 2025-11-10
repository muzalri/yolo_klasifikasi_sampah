# 🗑️ Klasifikasi Sampah dengan YOLO

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![PyTorch](https://img.shields.io/badge/PyTorch-2.5.1-orange?logo=pytorch)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-00ADD8?logo=yolo)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688?logo=fastapi)
![License](https://img.shields.io/badge/License-MIT-green)

Sistem klasifikasi sampah real-time menggunakan YOLOv8 yang mengklasifikasikan sampah ke dalam kategori **Organik (🌿)** dan **Anorganik/Dapat Didaur Ulang (♻️)**. Dilengkapi dengan streaming kamera mobile dengan dukungan HTTPS dan antarmuka web yang intuitif.

## ✨ Fitur

- 🎯 **Akurasi Tinggi**: 94.7% akurasi klasifikasi pada 22,564 gambar
- 📱 **Mobile-First**: UI web responsif yang dioptimalkan untuk streaming kamera smartphone
- 🔒 **Akses Aman**: HTTPS dengan sertifikat self-signed + integrasi Ngrok untuk akses publik
- ⚡ **Inferensi Real-Time**: Backend berbasis FastAPI dengan dukungan GPU/CPU
- 🎨 **UI Modern**: Desain gradien dengan overlay hasil animasi dan bar confidence
- 📤 **Input Ganda**: Dukungan streaming kamera + upload file
- 🚀 **Deploy Mudah**: Script satu perintah untuk HTTPS lokal dan tunneling Ngrok

## 📊 Performa Model

- **Arsitektur**: YOLOv8n-cls (klasifikasi)
- **Dataset Training**: 22,564 gambar (18,051 train / 4,513 validasi)
- **Kelas**: 2 (O=Organik, R=Anorganik)
- **Akurasi**: 94.7% (top-1), 100% (top-5)
- **Waktu Training**: 20 epoch (~10 menit pada GTX 1650 4GB)
- **Ukuran Model**: 3.0 MB

## 🛠️ Tech Stack

- **Deep Learning**: YOLOv8 (Ultralytics 8.3.227), PyTorch 2.5.1+cu121
- **Backend**: FastAPI, Uvicorn dengan dukungan SSL
- **Frontend**: Vanilla JavaScript dengan CSS responsif
- **Deployment**: Sertifikat SSL self-signed, tunneling Ngrok
- **Dataset**: [Kaggle Waste Classification Data](https://www.kaggle.com/datasets/techsash/waste-classification-data)

## 📁 Struktur Proyek

```
yolo_klasifikasi_sampah/
├── data/
│   ├── classification.yaml      # Konfigurasi data YOLOv8
│   └── images/                  # Split train/val (dikecualikan dari git)
├── runs/
│   └── classify/train6/
│       └── weights/best.pt      # Model terlatih (dikecualikan dari git)
├── scripts/
│   ├── prepare_data.py          # Persiapan dataset dengan dukungan Kaggle
│   ├── infer_server.py          # Server inferensi HTTPS dengan SSL
│   └── infer_server_ngrok.py    # Server HTTP untuk deployment Ngrok
├── web/
│   └── index.html               # Antarmuka web yang dioptimalkan untuk mobile
├── train.py                     # Wrapper training
├── start_ngrok.ps1              # Setup Ngrok otomatis (PowerShell)
├── start_ngrok.bat              # Setup Ngrok otomatis (Batch)
├── NGROK_GUIDE.md               # Dokumentasi lengkap Ngrok
└── requirements.txt             # Dependencies Python
```

## 🚀 Quick Start (Windows PowerShell)

### 1️⃣ Instalasi

```powershell
# Buat virtual environment
python -m venv .venv

# Aktifkan virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### 2️⃣ Persiapan Dataset

**Opsi A: Download Manual dari Kaggle**

1. Download dataset dari [Kaggle Waste Classification Data](https://www.kaggle.com/datasets/techsash/waste-classification-data)
2. Extract ke folder, misalnya `D:\datasets\waste_kaggle`

**Opsi B: Download Otomatis (memerlukan Kaggle API)**

```powershell
python scripts\prepare_data.py --kaggle-dataset techsash/waste-classification-data --out data --mode classification
```

**Persiapan Data untuk Training:**

```powershell
python scripts\prepare_data.py --src D:\datasets\waste_kaggle --out data --mode classification --val-split 0.2
```

Perintah ini akan membuat `data/classification.yaml` yang menunjuk ke `data/images/train` dan `data/images/val`.

### 3️⃣ Training Model

```powershell
python train.py --mode classification --data data\classification.yaml --epochs 20 --batch 4 --weights yolov8n-cls.pt
```

**Parameter Penting:**
- `--epochs 20`: Jumlah epoch training
- `--batch 4`: Ukuran batch (sesuaikan dengan VRAM GPU Anda)
- `--weights yolov8n-cls.pt`: Model pretrained YOLOv8 nano classification

Model hasil training akan disimpan di `runs/classify/trainN/weights/best.pt`

### 4️⃣ Menjalankan Server Inferensi

**Opsi A: HTTPS Lokal (untuk jaringan lokal)**

```powershell
# Jalankan server HTTPS dengan SSL self-signed
python scripts\infer_server.py
```

Buka browser mobile Anda dan akses: `https://<IP_PC_ANDA>:8000/`
- Ganti `<IP_PC_ANDA>` dengan IP lokal komputer Anda (cek dengan `ipconfig`)
- Contoh: `https://192.168.18.8:8000/`
- **Note**: Browser akan menampilkan warning keamanan karena sertifikat self-signed. Klik "Advanced" → "Proceed to site"

**Opsi B: Ngrok (untuk akses publik HTTPS)**

```powershell
# Jalankan server HTTP
python scripts\infer_server_ngrok.py

# Di terminal terpisah, jalankan ngrok
ngrok http 8000
```

Atau gunakan script otomatis:

```powershell
# PowerShell
.\start_ngrok.ps1

# Atau Command Prompt
start_ngrok.bat
```

Ngrok akan memberikan URL publik HTTPS seperti `https://abc123.ngrok-free.app` yang bisa diakses dari mana saja.

📖 **Lihat [NGROK_GUIDE.md](NGROK_GUIDE.md) untuk panduan lengkap setup Ngrok**

## 📱 Cara Menggunakan Aplikasi Web

1. **Akses URL** dari browser mobile (Chrome/Safari)
2. **Izinkan akses kamera** ketika diminta
3. **Arahkan kamera** ke sampah yang ingin diklasifikasi
4. **Hasil klasifikasi** akan muncul secara real-time dengan:
   - 🌿 **ORGANIK** (hijau) untuk sampah organik
   - ♻️ **ANORGANIK** (biru) untuk sampah yang dapat didaur ulang
   - **Persentase confidence** dalam bentuk progress bar

**Alternatif**: Gunakan tombol **"Upload Gambar"** untuk mengklasifikasi foto yang sudah ada.

## 💡 Tips dan Troubleshooting

### Firewall
Pastikan PC Anda mengizinkan koneksi masuk pada port 8000:
```powershell
New-NetFirewallRule -DisplayName "YOLO Inference Server" -Direction Inbound -LocalPort 8000 -Protocol TCP -Action Allow
```

### GPU vs CPU
- **Training**: Memerlukan GPU (minimal 4GB VRAM). Gunakan `--batch 4` untuk GTX 1650 4GB
- **Inferensi**: Bisa menggunakan CPU, tapi GPU lebih cepat untuk real-time

### Cek IP Lokal
```powershell
ipconfig | Select-String "IPv4"
```

### Model Path
Server mencari model di:
1. `runs/classify/train6/weights/best.pt` (hasil training Anda)
2. `best.pt` (jika ada di root folder)
3. `yolov8n-cls.pt` (download otomatis jika tidak ada)

## 📝 Catatan

- Dataset berisi 22,564 gambar sampah dengan 2 kategori
- Model classification lebih sederhana dan cocok untuk klasifikasi level gambar
- Untuk object detection (mendeteksi posisi sampah dalam gambar), diperlukan anotasi bounding box
- File besar seperti dataset, model weights, dan virtual environment sudah dikecualikan dari git melalui `.gitignore`

## 🎓 Requirements

- **Python**: 3.9 atau lebih tinggi
- **CUDA**: 12.1 (untuk training dengan GPU)
- **RAM**: Minimal 8GB
- **VRAM**: Minimal 4GB untuk training (GTX 1650 atau lebih tinggi)
- **Storage**: ~5GB untuk dataset + model + dependencies

## 📄 Lisensi

Project ini menggunakan lisensi MIT. Lihat file `LICENSE` untuk detail lengkap.

## 🙏 Acknowledgments

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) - Framework YOLO
- [Kaggle Waste Classification Dataset](https://www.kaggle.com/datasets/techsash/waste-classification-data) - Dataset
- [FastAPI](https://fastapi.tiangolo.com/) - Web framework untuk API
- [Ngrok](https://ngrok.com/) - Tunneling service untuk akses publik

## 👨‍💻 Pengembangan Lebih Lanjut

Berikut adalah ide pengembangan yang bisa dilakukan:

- [ ] Menambahkan lebih banyak kategori sampah (plastik, kertas, logam, kaca, dll.)
- [ ] Implementasi object detection untuk mendeteksi posisi sampah dalam gambar
- [ ] Export model ke format ONNX/TensorRT untuk inferensi lebih cepat
- [ ] Implementasi WebSocket untuk streaming real-time dengan latency rendah
- [ ] Menambahkan fitur batch prediction untuk multiple images
- [ ] Integrasi dengan database untuk tracking hasil klasifikasi
- [ ] Deployment ke cloud (AWS, Azure, GCP)
- [ ] Mobile app native (Android/iOS) dengan TFLite

---

**Dibuat dengan ❤️ untuk lingkungan yang lebih bersih**


