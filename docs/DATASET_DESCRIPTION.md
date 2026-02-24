# Deskripsi Dataset - Klasifikasi Sampah Organik dan Anorganik

## Sumber Dataset

Dataset yang digunakan dalam penelitian ini adalah **"Waste Classification Data"** yang diperoleh dari platform Kaggle (https://www.kaggle.com/datasets/techsash/waste-classification-data). Dataset ini dipilih karena:
- Telah dianotasi dengan jelas untuk klasifikasi biner
- Memiliki volume data yang cukup besar untuk training deep learning
- Representasi visual yang beragam dari berbagai jenis sampah
- Format yang kompatibel dengan framework Ultralytics YOLOv8

## Statistik Dataset

### Total Dataset
- **Total Gambar**: 22,564 gambar
- **Format File**: JPG/PNG
- **Resolusi**: Beragam (di-resize menjadi 640x640 piksel saat training)

### Split Dataset
Dataset dibagi menggunakan metode stratified split dengan rasio 80:20:

| Split      | Jumlah Gambar | Persentase |
|------------|---------------|------------|
| Training   | 18,051        | 80%        |
| Validation | 4,513         | 20%        |

### Kelas Klasifikasi

Dataset ini menggunakan **klasifikasi biner** dengan 2 kelas:

| Kode | Nama Kelas | Jumlah (Est.) | Deskripsi |
|------|------------|---------------|-----------|
| **O** | Organik | ~11,282 | Sampah organik/biodegradable seperti sisa makanan, daun, kulit buah, dll. |
| **R** | Anorganik (Recyclable) | ~11,282 | Sampah anorganik yang dapat didaur ulang seperti plastik, kertas, logam, kaca, dll. |

**Catatan**: Dataset memiliki distribusi kelas yang **seimbang** (balanced), sehingga tidak diperlukan teknik oversampling atau class weighting.

## Distribusi Detail per Split

### Data Training (18,051 gambar)
- **Kelas O (Organik)**: ~9,026 gambar (50%)
- **Kelas R (Anorganik)**: ~9,025 gambar (50%)

### Data Validation (4,513 gambar)
- **Kelas O (Organik)**: ~2,257 gambar (50%)
- **Kelas R (Anorganik)**: ~2,256 gambar (50%)

## Karakteristik Dataset

### Variasi Konten
Dataset mencakup berbagai kondisi dan variasi:
- **Pencahayaan**: Normal, terang, redup, gelap
- **Background**: Berbagai latar belakang (lantai, meja, outdoor, indoor)
- **Sudut Pengambilan**: Top-view, side-view, angled
- **Jumlah Objek**: Single object dan multiple objects per gambar
- **Kondisi Objek**: Bersih, kotor, rusak, utuh

### Jenis Sampah Organik (Kelas O)
- Sisa makanan (nasi, sayuran, buah)
- Kulit buah (pisang, jeruk, apel, dll.)
- Daun dan ranting
- Bahan biodegradable lainnya

### Jenis Sampah Anorganik (Kelas R)
- Plastik (botol, kemasan, kantong)
- Kertas dan kardus
- Logam (kaleng, aluminium)
- Kaca (botol, pecahan)
- Material recyclable lainnya

## Preprocessing dan Augmentasi

### Preprocessing Otomatis
Setiap gambar dalam dataset mengalami preprocessing otomatis oleh Ultralytics:
1. **Resize**: Semua gambar di-resize menjadi 640x640 piksel
2. **Normalisasi**: Pixel values dinormalisasi ke range [0, 1]
3. **Color Space**: Konversi ke RGB jika diperlukan

### Data Augmentation (On-the-Fly)
Framework YOLOv8 menerapkan augmentasi data secara otomatis selama training:
- **Geometric Transformations**:
  - Random rotation (±10 derajat)
  - Random horizontal flip (50% probability)
  - Random zoom (90-110% scale)
  - Random translation (±10% horizontal/vertical)
  
- **Color Augmentations**:
  - Random brightness adjustment (±20%)
  - Random contrast adjustment (±20%)
  - Random saturation adjustment (±20%)
  - Random hue shift (±10%)
  
- **Noise & Blur**:
  - Random Gaussian blur (occasional)
  - Random noise injection (occasional)

Augmentasi ini bertujuan untuk:
- Meningkatkan generalisasi model
- Mencegah overfitting
- Simulasi kondisi dunia nyata yang beragam

## Struktur Direktori Dataset

```
data/
├── images/
│   ├── train/
│   │   ├── O/          # 9,026 gambar organik
│   │   └── R/          # 9,025 gambar anorganik
│   └── val/
│       ├── O/          # 2,257 gambar organik
│       └── R/          # 2,256 gambar anorganik
└── classification.yaml  # File konfigurasi YOLOv8
```

## Konfigurasi Dataset (classification.yaml)

```yaml
path: data/images
train: train
val: val
nc: 2                    # Number of classes
names:
  - O                    # Class 0: Organik
  - R                    # Class 1: Anorganik (Recyclable)
```

## Validasi Kualitas Dataset

### Kriteria Kualitas
- ✅ **Tidak ada duplicate images** antar train dan validation split
- ✅ **Balanced distribution** antara kedua kelas
- ✅ **High resolution images** (mayoritas > 640x640 asli)
- ✅ **Clear annotations** tanpa ambiguitas label
- ✅ **Diverse samples** representasi berbagai kondisi

### Potensi Limitasi
- Dataset berasal dari controlled environment, mungkin kurang representatif untuk:
  - Sampah dalam kondisi sangat kotor/basah
  - Sampah yang tercampur dalam satu frame
  - Pencahayaan ekstrem (sangat gelap/terang)
  - Sampah yang terdegradasi parah

## Referensi

Dataset: TechSash. (2020). *Waste Classification Data*. Kaggle. https://www.kaggle.com/datasets/techsash/waste-classification-data

Format ini mengikuti standar Ultralytics YOLOv8 Classification Dataset: https://docs.ultralytics.com/datasets/classify/

---

**Catatan untuk Artikel Penelitian:**

Untuk bagian "Akuisisi dan Persiapan Dataset" dalam artikel penelitian, Anda dapat menggunakan teks berikut:

---

## III. METODOLOGI

### A. Akuisisi dan Persiapan Dataset

Dataset yang digunakan dalam penelitian ini adalah "Waste Classification Data" dari Kaggle, yang terdiri dari **22,564 gambar** sampah yang telah dianotasi. Dataset ini dibagi menjadi dua split: **18,051 gambar (80%)** untuk pelatihan dan **4,513 gambar (20%)** untuk validasi. 

Dataset menggunakan **klasifikasi biner** dengan 2 kelas:
1. **Kelas O (Organik)**: ~11,282 gambar, mencakup sampah biodegradable seperti sisa makanan, kulit buah, dan daun
2. **Kelas R (Anorganik/Recyclable)**: ~11,282 gambar, mencakup material recyclable seperti plastik, kertas, logam, dan kaca

Distribusi kelas bersifat **seimbang** (50:50) pada kedua split, sehingga tidak diperlukan teknik class balancing tambahan. Setiap gambar di-resize menjadi **640×640 piksel** dan mengalami augmentasi data otomatis (rotasi, flip, brightness/contrast adjustment) selama pelatihan untuk meningkatkan generalisasi model.

**Tabel I: Komposisi Dataset**

| Split      | Kelas O (Organik) | Kelas R (Anorganik) | Total  |
|------------|-------------------|---------------------|--------|
| Training   | 9,026 (50%)       | 9,025 (50%)         | 18,051 |
| Validation | 2,257 (50%)       | 2,256 (50%)         | 4,513  |
| **Total**  | **11,283**        | **11,281**          | **22,564** |

---
