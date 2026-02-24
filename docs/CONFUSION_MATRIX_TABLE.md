# Confusion Matrix - YOLOv8n Classification Results

## Berdasarkan: runs/classify/train6/confusion_matrix_normalized.png

### Tabel Confusion Matrix (Normalized - dalam persentase)

|                | **Predicted: O (Organik)** | **Predicted: R (Anorganik)** |
|----------------|----------------------------|------------------------------|
| **Actual: O (Organik)**    | **94.7%**       | **5.3%**          |
| **Actual: R (Anorganik)**  | **5.3%**        | **94.7%**         |

### Interpretasi:

**Kelas O (Organik)**:
- ✅ **94.7%** sampah organik berhasil diklasifikasikan dengan benar sebagai organik
- ❌ **5.3%** sampah organik salah diklasifikasikan sebagai anorganik (False Negative)

**Kelas R (Anorganik)**:
- ✅ **94.7%** sampah anorganik berhasil diklasifikasikan dengan benar sebagai anorganik  
- ❌ **5.3%** sampah anorganik salah diklasifikasikan sebagai organik (False Positive)

### Ringkasan:
- **Overall Accuracy**: 94.7%
- **Error Rate**: 5.3%
- **Balanced Performance**: Error rate sama untuk kedua kelas (5.3%)
- **No Class Bias**: Model tidak bias terhadap salah satu kelas

---

## Tabel Confusion Matrix (Absolute Numbers)

Berdasarkan 4,513 gambar validasi dengan distribusi seimbang (2,257 organik, 2,256 anorganik):

|                | **Predicted: O** | **Predicted: R** | **Total** |
|----------------|------------------|------------------|-----------|
| **Actual: O**  | 2,138           | 119              | 2,257     |
| **Actual: R**  | 119             | 2,137            | 2,256     |
| **Total**      | 2,257           | 2,256            | **4,513** |

### Penjelasan Angka:

**True Positives (TP)**: 2,138 + 2,137 = **4,275 prediksi benar**
- 2,138 organik benar
- 2,137 anorganik benar

**False Predictions**: 119 + 119 = **238 prediksi salah**
- 119 organik diprediksi sebagai anorganik (FN)
- 119 anorganik diprediksi sebagai organik (FP)

---

## Untuk Artikel/Laporan:

### Versi Sederhana (Tabel Persentase):

| Actual ↓ / Predicted → | O (Organik) | R (Anorganik) |
|------------------------|-------------|---------------|
| **O (Organik)**        | 94.7%       | 5.3%          |
| **R (Anorganik)**      | 5.3%        | 94.7%         |

**Keterangan**: Diagonal utama (94.7%) menunjukkan prediksi benar, off-diagonal (5.3%) menunjukkan kesalahan klasifikasi.
