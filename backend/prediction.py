"""
backend/prediction.py
Memuat model hasil training dan memprediksi judul berita (tanpa training ulang).
"""
from __future__ import annotations

import json
from functools import lru_cache

import joblib
import numpy as np

from .preprocessing import MODEL_DIR, bangun_fitur, muat_config

LABEL = {0: "Non-clickbait", 1: "Clickbait"}

# Nama ramah untuk fitur tambahan (dipakai pada penjelasan)
NAMA_CIRI = {
    "ada_angka":   "angka",
    "ada_tanya":   "tanda tanya",
    "ada_seru":    "tanda seru",
    "ada_pancing": "kata pancingan (mis. ini, begini, ternyata, cara)",
    "ada_kutip":   "tanda kutip",
}

# Ambang kepastian untuk model TANPA probabilitas (SVM). Heuristik berdasar jarak skor ke 0,
# diamati pada data uji: makin jauh dari 0, makin tinggi proporsi prediksi yang benar.
# Ini BUKAN probabilitas.
AMBANG_KEPASTIAN = (0.25, 0.5)


# --------------------------------------------------------------------------- muat model
@lru_cache(maxsize=1)
def muat_model() -> dict:
    """Muat semua komponen dari folder model/ (hanya sekali per proses)."""
    butuh = ["best_model.joblib", "tfidf_vectorizer.joblib", "scaler.joblib",
             "preprocessing_config.json", "model_info.json"]
    hilang = [f for f in butuh if not (MODEL_DIR / f).exists()]
    if hilang:
        raise FileNotFoundError(f"File model tidak lengkap di {MODEL_DIR}: {hilang}")

    model = joblib.load(MODEL_DIR / "best_model.joblib")
    tfidf = joblib.load(MODEL_DIR / "tfidf_vectorizer.joblib")
    scaler = joblib.load(MODEL_DIR / "scaler.joblib")
    with open(MODEL_DIR / "model_info.json", encoding="utf-8") as f:
        info = json.load(f)
    cfg = muat_config()
    nama_fitur = np.array(list(tfidf.get_feature_names_out()) + cfg["fitur_biner"] + cfg["fitur_numerik"])
    assert len(nama_fitur) == model.coef_.shape[1], "Jumlah fitur model tidak cocok dengan TF-IDF + fitur tambahan"
    return {"model": model, "tfidf": tfidf, "scaler": scaler, "info": info, "cfg": cfg,
            "nama_fitur": nama_fitur, "punya_proba": hasattr(model, "predict_proba")}


def _kepastian(skor: float) -> str:
    a = abs(skor)
    return "rendah" if a < AMBANG_KEPASTIAN[0] else ("sedang" if a < AMBANG_KEPASTIAN[1] else "tinggi")


# --------------------------------------------------------------------------- prediksi satu judul
def prediksi_judul(judul: str, top_k: int = 5) -> dict:
    """
    Prediksi satu judul berita.
    Mengembalikan dict: label, skor, probabilitas (None jika model tidak mendukung),
    jenis_skor, kepastian, ciri_terdeteksi, istilah_berpengaruh, penjelasan, peringatan.
    """
    if judul is None or not isinstance(judul, str) or judul.strip() == "":
        raise ValueError("Judul berita tidak boleh kosong.")

    k = muat_model()
    model, nama_fitur = k["model"], k["nama_fitur"]
    X, teks, fitur = bangun_fitur([judul], k["tfidf"], k["scaler"])
    teks, fitur = teks[0], fitur[0]

    kelas = int(model.predict(X)[0])
    skor = float(model.decision_function(X)[0])
    proba = float(model.predict_proba(X)[0, 1]) if k["punya_proba"] else None

    # Kontribusi tiap fitur = koefisien x nilai fitur (model linear). Positif -> condong Clickbait.
    x = X.toarray().ravel()
    kontribusi = model.coef_.ravel() * x
    arah = kontribusi if kelas == 1 else -kontribusi          # positif = mendukung label terprediksi
    n_teks = len(nama_fitur) - len(k["cfg"]["fitur_biner"]) - len(k["cfg"]["fitur_numerik"])

    idx_teks = [i for i in np.argsort(-arah[:n_teks]) if x[i] > 0 and arah[i] > 0][:top_k]
    istilah = [str(nama_fitur[i]) for i in idx_teks]
    ciri_aktif = [c for c in k["cfg"]["fitur_biner"] if fitur[c]]
    ciri_mendukung = [NAMA_CIRI[c] for c in ciri_aktif if arah[n_teks + k["cfg"]["fitur_biner"].index(c)] > 0]

    peringatan = []
    if teks.strip() == "":
        peringatan.append("Judul tidak memiliki kata bermakna setelah preprocessing; "
                          "prediksi hanya bersandar pada fitur tambahan dan kurang dapat diandalkan.")

    # ---- penjelasan singkat
    label = LABEL[kelas]
    kalimat = [f"Judul ini diprediksi sebagai {label}."]
    if ciri_mendukung:
        kalimat.append("Ciri yang mendukung: " + ", ".join(ciri_mendukung) + ".")
    if istilah:
        kalimat.append("Kata/frasa (bentuk dasar setelah stemming) yang paling mendorong prediksi: "
                       + ", ".join(f"'{t}'" for t in istilah) + ".")
    if not ciri_mendukung and not istilah:
        kalimat.append("Tidak ada satu ciri yang menonjol; keputusan berasal dari gabungan banyak fitur kecil.")
    if proba is not None:
        kalimat.append(f"Probabilitas Clickbait = {proba:.1%}.")
        jenis_skor = "probabilitas (predict_proba)"
        kepastian = "tinggi" if max(proba, 1 - proba) >= 0.8 else ("sedang" if max(proba, 1 - proba) >= 0.65 else "rendah")
    else:
        arah_skor = "Clickbait" if skor > 0 else "Non-clickbait"
        kalimat.append(f"Skor keputusan SVM = {skor:+.3f} (positif -> Clickbait, negatif -> Non-clickbait; "
                       f"saat ini condong {arah_skor}). Skor ini adalah jarak ke batas keputusan, "
                       "bukan probabilitas; makin jauh dari 0 makin yakin.")
        jenis_skor = "skor keputusan (decision_function), bukan probabilitas"
        kepastian = _kepastian(skor)
    kalimat.append(f"Tingkat kepastian relatif: {kepastian}.")

    return {
        "judul": judul, "label": label, "label_id": kelas,
        "skor": skor, "probabilitas": proba, "jenis_skor": jenis_skor, "kepastian": kepastian,
        "ciri_terdeteksi": [NAMA_CIRI[c] for c in ciri_aktif],
        "istilah_berpengaruh": istilah, "teks_praproses": teks,
        "penjelasan": " ".join(kalimat), "peringatan": peringatan,
    }


# --------------------------------------------------------------------------- prediksi banyak judul
def prediksi_banyak(daftar_judul: list[str]) -> list[dict]:
    """
    Prediksi cepat untuk banyak judul (tanpa penjelasan rinci). Dipakai oleh batch_prediction.py.
    Setiap elemen: label, label_id, skor, probabilitas, kepastian.
    """
    if len(daftar_judul) == 0:
        return []
    k = muat_model()
    model = k["model"]
    X, _, _ = bangun_fitur(list(daftar_judul), k["tfidf"], k["scaler"])
    kelas = model.predict(X)
    skor = model.decision_function(X)
    proba = model.predict_proba(X)[:, 1] if k["punya_proba"] else [None] * len(kelas)
    hasil = []
    for c, s, p in zip(kelas, skor, proba):
        if p is None:
            kep = _kepastian(float(s))
        else:
            m = max(float(p), 1 - float(p)); kep = "tinggi" if m >= 0.8 else ("sedang" if m >= 0.65 else "rendah")
        hasil.append({"label": LABEL[int(c)], "label_id": int(c), "skor": float(s),
                      "probabilitas": None if p is None else float(p), "kepastian": kep})
    return hasil
