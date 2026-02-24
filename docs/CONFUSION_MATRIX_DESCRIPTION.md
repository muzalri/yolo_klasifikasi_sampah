# Deskripsi Confusion Matrix untuk Artikel Penelitian

## Versi Deskriptif (Recommended)

Matriks konfusi pada Tabel [X] memberikan wawasan mendalam mengenai sensitivitas model terhadap setiap kelas. Tabel ini menampilkan proporsi prediksi yang benar dan salah untuk masing-masing kelas dalam format persentase, dengan baris mewakili kelas aktual dan kolom mewakili kelas yang diprediksi oleh model.

**Kelas Organik (O):** Dari total 2,257 sampel organik pada dataset validasi, model berhasil mengidentifikasi **94.7%** (2,138 sampel) dengan benar sebagai organik. Hanya **5.3%** (119 sampel) yang mengalami kesalahan prediksi (misklasifikasi), dimana sampah organik terdeteksi sebagai anorganik. Ini menunjukkan bahwa model memiliki sensitivitas tinggi terhadap karakteristik visual sampah organik seperti tekstur, warna, dan bentuk khas bahan biodegradable.

**Kelas Anorganik (R):** Kinerja model pada kelas anorganik menunjukkan konsistensi yang sama, dengan tingkat akurasi **94.7%** (2,137 dari 2,256 sampel) untuk prediksi yang benar. Kesalahan klasifikasi dimana sampah anorganik diprediksi sebagai organik juga sebesar **5.3%** (119 sampel), menunjukkan bahwa model tidak memiliki bias terhadap salah satu kelas.

Tingginya nilai pada diagonal utama confusion matrix (94.7% untuk kedua kelas) mengindikasikan bahwa model memiliki **diskriminabilitas yang sangat baik** dalam membedakan kedua kategori sampah. Distribusi error yang seimbang (5.3% pada kedua off-diagonal) memvalidasi bahwa model tidak cenderung overpredict salah satu kelas, meskipun terdapat variasi visual yang tinggi pada objek sampah dalam hal bentuk, ukuran, kondisi, dan latar belakang.

---

## Versi Alternatif (Lebih Teknis)

**Tabel [X]: Normalized Confusion Matrix Model YOLOv8n-cls**

| Actual ↓ / Predicted → | O (Organik) | R (Anorganik) |
|------------------------|-------------|---------------|
| **O (Organik)**        | 0.947       | 0.053         |
| **R (Anorganik)**      | 0.053       | 0.947         |

Tabel [X] menampilkan normalized confusion matrix yang menggambarkan distribusi prediksi model pada dataset validasi (n=4,513). Matriks ini memberikan wawasan kuantitatif mengenai kinerja klasifikasi per kelas:

**Analisis Baris Pertama (Kelas Organik):**
Sel (O, O) menunjukkan nilai **0.947**, yang berarti dari semua sampel organik yang sebenarnya, **94.7%** berhasil diklasifikasikan dengan benar. Sementara sel (O, R) menunjukkan nilai **0.053**, mengindikasikan bahwa **5.3%** sampah organik salah diprediksi sebagai anorganik. Nilai False Negative Rate yang rendah ini menunjukkan bahwa model memiliki **sensitivitas tinggi** (high recall) terhadap kelas organik.

**Analisis Baris Kedua (Kelas Anorganik):**
Sel (R, R) menampilkan nilai **0.947**, menunjukkan bahwa **94.7%** sampah anorganik berhasil teridentifikasi dengan benar. Sel (R, O) dengan nilai **0.053** mengindikasikan bahwa **5.3%** sampah anorganik salah diklasifikasikan sebagai organik. False Positive Rate yang rendah ini menunjukkan bahwa model juga memiliki **presisi tinggi**.

**Interpretasi Overall:**
Diagonal utama (0.947, 0.947) yang tinggi dan off-diagonal (0.053, 0.053) yang rendah serta simetris mengindikasikan bahwa model memiliki:
1. **Balanced accuracy** — tidak ada bias terhadap salah satu kelas
2. **High discriminative power** — mampu membedakan kedua kategori dengan jelas
3. **Generalization capability** — tetap akurat meskipun menghadapi variasi visual yang tinggi (pencahayaan, sudut, background, kondisi objek)

---

## Versi Ringkas (untuk Artikel Singkat)

Tabel [X] menampilkan normalized confusion matrix model pada dataset validasi. Diagonal utama menunjukkan tingkat akurasi per kelas, dimana kelas organik mencapai **94.7%** (sel O,O) dan kelas anorganik juga **94.7%** (sel R,R). Off-diagonal yang menunjukkan kesalahan klasifikasi hanya sebesar **5.3%** untuk kedua arah (sel O,R dan R,O), mengindikasikan error rate yang rendah dan seimbang. Kinerja yang simetris ini memvalidasi bahwa model tidak bias dan memiliki kemampuan diskriminasi yang sangat baik meskipun terdapat variabilitas visual tinggi pada objek sampah.

---

## Versi dengan Data Absolut

**Tabel [X]: Confusion Matrix Model YOLOv8n-cls (Absolute Numbers)**

| Actual ↓ / Predicted → | O (Organik) | R (Anorganik) | Total |
|------------------------|-------------|---------------|-------|
| **O (Organik)**        | 2,138       | 119           | 2,257 |
| **R (Anorganik)**      | 119         | 2,137         | 2,256 |
| **Total**              | 2,257       | 2,256         | 4,513 |

Tabel [X] menampilkan confusion matrix dalam jumlah absolut untuk memberikan perspektif kuantitatif. Dari **2,257 sampel organik**, model berhasil mengklasifikasikan **2,138 sampel (94.7%)** dengan benar, sementara **119 sampel (5.3%)** salah diprediksi sebagai anorganik. Untuk kelas anorganik, dari **2,256 sampel**, **2,137 sampel (94.7%)** terklasifikasi benar dan **119 sampel (5.3%)** salah diprediksi sebagai organik.

Total prediksi benar mencapai **4,275 sampel** dari **4,513 sampel validasi**, menghasilkan overall accuracy **94.73%**. Distribusi kesalahan yang identik (119 sampel untuk FP dan FN) menunjukkan bahwa model memiliki **symmetric error pattern**, yang merupakan karakteristik positif karena mengindikasikan tidak adanya class imbalance dalam prediksi.

---

## Pilihan Terbaik untuk Artikel IEEE/Jurnal

Berikut rekomendasi teks yang paling sesuai untuk artikel formal:

---

### Hasil dan Diskusi

#### Analisis Confusion Matrix

Tabel II menampilkan normalized confusion matrix yang menggambarkan distribusi prediksi model YOLOv8n-cls pada dataset validasi (n=4,513 gambar). Matriks ini memberikan wawasan mendalam mengenai sensitivitas dan spesifisitas model terhadap setiap kelas.

**Tabel II: Normalized Confusion Matrix**

| Actual ↓ / Predicted → | O (Organik) | R (Anorganik) |
|------------------------|-------------|---------------|
| **O (Organik)**        | **0.947**   | 0.053         |
| **R (Anorganik)**      | 0.053       | **0.947**     |

Dari tabel di atas, dapat diamati bahwa:

1. **Kelas Organik (Baris 1):** Model berhasil mengidentifikasi **94.7%** (2,138/2,257) sampah organik dengan benar (sel O→O). Kesalahan klasifikasi sebesar **5.3%** (119/2,257) terjadi ketika sampah organik salah diprediksi sebagai anorganik (sel O→R). Nilai True Positive Rate yang tinggi ini menunjukkan bahwa model memiliki sensitivitas (recall) yang baik terhadap karakteristik visual sampah organik seperti tekstur irregular, warna natural, dan bentuk organic shapes.

2. **Kelas Anorganik (Baris 2):** Kinerja model pada kelas anorganik menunjukkan konsistensi yang sama, dengan **94.7%** (2,137/2,256) prediksi benar (sel R→R) dan **5.3%** (119/2,256) kesalahan klasifikasi (sel R→O). Ini mengindikasikan bahwa model juga memiliki presisi tinggi dalam mengenali material recyclable seperti plastik, logam, dan kaca.

3. **Balanced Performance:** Nilai diagonal utama yang identik (**0.947, 0.947**) dan off-diagonal yang simetris (**0.053, 0.053**) mengindikasikan bahwa model tidak memiliki bias terhadap salah satu kelas. Distribusi error yang seimbang ini memvalidasi efektivitas strategi balanced dataset (50:50 split) yang diterapkan selama training.

Tingginya nilai pada diagonal utama confusion matrix menunjukkan bahwa model memiliki **discriminative power yang sangat baik** dalam membedakan kedua kategori sampah. Model mampu mempertahankan akurasi tinggi meskipun menghadapi variabilitas visual yang signifikan pada objek sampah, termasuk variasi pencahayaan (terang, redup, backlit), sudut pengambilan (top-view, side-view), kondisi objek (bersih, kotor, rusak), dan latar belakang yang beragam.

---

**Catatan:** Pilih versi yang paling sesuai dengan style guide jurnal/konferensi target Anda!
