
id,title
1,"Ternyata Ini Alasan Harga Cabai Melonjak Tajam, Nomor 3 Bikin Kaget!"
2,Pemerintah Umumkan Kenaikan Upah Minimum Provinsi Tahun Depan
3,Begini Cara Mudah Hemat Listrik yang Jarang Diketahui
4,Bank Indonesia Tahan Suku Bunga Acuan pada Rapat Bulanan
5,Kenapa Artis Ini Mendadak Menghilang? Fakta di Baliknya Mengejutkan
6,Polisi Tangkap Tiga Tersangka Pencurian Kendaraan Bermotor di Jakarta
7,"Wow, Inilah Rahasia Awet Muda yang Dipakai Para Selebriti"
8,Timnas Indonesia Menang 2-0 atas Vietnam di Laga Kualifikasi
9,

# CLICKWISE

Sistem deteksi **clickbait** pada judul berita berbahasa Indonesia menggunakan **TF-IDF** dan **Support Vector Machine (SVM)**, dengan antarmuka web **Streamlit**.

Proyek akhir mata kuliah Text Mining: *Pengembangan Sistem Deteksi Clickbait pada Judul Berita Bahasa Indonesia Menggunakan TF-IDF dan Support Vector Machine Berbasis Website*.

## Fitur

- **Dashboard**: ringkasan model dan metrik evaluasi.
- **Prediksi Satu Judul**: hasil klasifikasi, skor, dan penjelasan singkat.
- **Prediksi CSV**: unggah banyak judul, lihat ringkasan, unduh hasil sebagai CSV.
- **Evaluasi Model**: perbandingan SVM vs Logistic Regression, laporan klasifikasi, dan confusion matrix.

Aplikasi hanya **memuat model hasil training** dari folder `model/`; tidak ada proses training saat aplikasi berjalan.

## Struktur proyek

```text
CLICKWISE/
├── model/
│   ├── best_model.joblib            # model klasifikasi terbaik
│   ├── tfidf_vectorizer.joblib      # TF-IDF (di-fit hanya pada data latih)
│   ├── scaler.joblib                # MaxAbsScaler untuk n_char dan n_word
│   ├── preprocessing_config.json    # stopword, definisi fitur tambahan, dll.
│   ├── stem_cache.json              # kamus stemming (mempercepat; opsional)
│   └── model_info.json              # info model dan metrik evaluasi
├── backend/
│   ├── preprocessing.py             # preprocessing judul (identik dengan training)
│   ├── prediction.py                # prediksi satu / banyak judul
│   └── batch_prediction.py          # klasifikasi CSV
├── assets/                          # gambar hasil evaluasi (opsional untuk aplikasi)
├── contoh_upload.csv                # contoh file untuk mencoba fitur Prediksi CSV
├── streamlit_app.py                 # aplikasi web
├── requirements.txt
└── README.md
```

## Menjalankan aplikasi (lokal / VS Code)

Prasyarat: Python 3.10 atau lebih baru.

```bash
# 1. masuk ke folder proyek
cd CLICKWISE

# 2. (disarankan) buat virtual environment
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

# 3. pasang dependensi
pip install -r requirements.txt

# 4. jalankan
streamlit run streamlit_app.py
```

Aplikasi terbuka di `http://localhost:8501`.

**Penting:** samakan versi `scikit-learn` di `requirements.txt` dengan versi saat training. Versinya tercatat di `model/model_info.json` pada `versi_library`. Aplikasi menampilkan peringatan di Dashboard bila berbeda.

## Format CSV untuk prediksi banyak judul

- Wajib ada satu kolom judul bernama `title`, `judul`, `judul_berita`, atau `headline` (atau pilih kolom secara manual di aplikasi).
- Pemisah `,` `;` tab atau `|` dikenali otomatis; encoding UTF-8 maupun Windows-1252.
- Maksimum 10.000 baris per file.
- Judul kosong tidak diprediksi tetapi tetap muncul di hasil dengan catatan.
- Kolom hasil yang ditambahkan: `hasil_klasifikasi`, `skor_keputusan`, `tingkat_kepastian`, `catatan`.

Dari terminal (tanpa antarmuka web):

```bash
python -m backend.batch_prediction input.csv hasil.csv
```

## Cara kerja singkat

1. **Preprocessing**: cleaning, case folding, tokenizing, stopword removal, stemming (Sastrawi).
2. **Fitur**: TF-IDF unigram + bigram digabung dengan 7 fitur tambahan (angka, tanda tanya, tanda seru, kata pancingan, tanda kutip, jumlah karakter, jumlah kata) yang dihitung dari judul asli.
3. **Klasifikasi**: SVM linear (`LinearSVC`). Logistic Regression digunakan sebagai pembanding pada representasi fitur yang sama.

## Catatan interpretasi

- SVM tidak menghasilkan probabilitas. Aplikasi menampilkan **skor keputusan** (jarak ke batas pemisah; positif = Clickbait). Nilai ini bukan probabilitas.
- "Tingkat kepastian" adalah indikasi kasar berdasarkan jarak skor dari 0, bukan jaminan.
- Model tidak sempurna; sebagian judul clickbait tidak terdeteksi (lihat recall kelas clickbait pada halaman Evaluasi Model). Gunakan sebagai alat bantu.
- Metrik lengkap dan terkini selalu tersedia di halaman **Evaluasi Model** (bersumber dari `model/model_info.json`).

## Melatih ulang model

Proses data, pelatihan, dan evaluasi ada di notebook Google Colab proyek. Setelah melatih ulang, salin seluruh isi folder `model/` hasil notebook ke folder `model/` proyek ini. Tidak ada perubahan kode yang diperlukan.
# CLICKWISE

# CLICKWISE - dependensi aplikasi
# PENTING: versi scikit-learn sebaiknya SAMA dengan versi saat model dilatih.
# Lihat model/model_info.json -> "versi_library" -> "scikit-learn", lalu ganti baris di bawah
# menjadi mis.  scikit-learn==1.6.1
streamlit>=1.30
scikit-learn==1.6.1
pandas>=2.0
numpy>=1.24
scipy>=1.10
joblib>=1.3
matplotlib>=3.7
Sastrawi>=1.0.1
