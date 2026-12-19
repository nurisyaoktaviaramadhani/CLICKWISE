"""
backend/batch_prediction.py
Klasifikasi banyak judul berita dari file CSV.

Alur: baca CSV -> cari kolom judul -> tangani judul kosong -> prediksi (pipeline yang SAMA
dengan prediksi satu judul) -> tambahkan kolom hasil -> simpan/unduh CSV.
"""
from __future__ import annotations

import io
import re
import time
from pathlib import Path

import pandas as pd

from . import preprocessing as pre
from .prediction import muat_model, prediksi_banyak

MAKS_BARIS = 10000                       # batas aman jumlah baris per file
UKURAN_CHUNK = 200                       # jumlah judul per kelompok (untuk progress bar)
ALIAS_KOLOM_JUDUL = ["title", "judul", "judul_berita", "headline", "judul_artikel", "news_title"]
DELIMITER_UMUM = [",", ";", "\t", "|"]


# --------------------------------------------------------------------------- error khusus
class CSVError(ValueError):
    """Dasar semua kesalahan CSV; pesannya aman ditampilkan langsung ke pengguna."""

class FileKosongError(CSVError): ...
class KolomJudulTidakDitemukanError(CSVError): ...
class TidakAdaJudulValidError(CSVError): ...
class TerlaluBanyakBarisError(CSVError): ...


# --------------------------------------------------------------------------- membaca CSV
def _ambil_bytes(sumber) -> bytes:
    if isinstance(sumber, (str, Path)):
        path = Path(sumber)
        if not path.exists():
            raise CSVError(f"File tidak ditemukan: {path}")
        return path.read_bytes()
    if isinstance(sumber, (bytes, bytearray)):
        return bytes(sumber)
    if hasattr(sumber, "read"):                      # file-like, termasuk UploadedFile Streamlit
        if hasattr(sumber, "seek"):
            sumber.seek(0)
        data = sumber.read()
        return data.encode("utf-8") if isinstance(data, str) else data
    raise CSVError("Sumber file tidak dikenali. Berikan path atau file CSV yang diunggah.")


def _decode(data: bytes) -> str:
    for enc in ("utf-8-sig", "utf-8", "cp1252"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("latin-1")


def baca_csv(sumber) -> pd.DataFrame:
    """Baca CSV apa adanya (semua kolom sebagai teks). Pemisah , ; tab | terdeteksi otomatis."""
    data = _ambil_bytes(sumber)
    if not data or not data.strip():
        raise FileKosongError("File kosong. Unggah file CSV yang berisi data.")
    if data[:2] == b"PK":
        raise CSVError("File ini tampaknya Excel (.xlsx), bukan CSV. Simpan ulang sebagai CSV lalu unggah lagi.")
    if b"\x00" in data[:4096]:
        raise CSVError("File bukan teks CSV yang valid.")

    teks = _decode(data)
    baris_pertama = next((b for b in teks.splitlines() if b.strip()), "")
    delim = max(DELIMITER_UMUM, key=baris_pertama.count)
    if baris_pertama.count(delim) == 0:
        delim = ","
    try:
        df = pd.read_csv(io.StringIO(teks), sep=delim, dtype=str, keep_default_na=False)
    except pd.errors.EmptyDataError:
        raise FileKosongError("File kosong. Unggah file CSV yang berisi data.")
    except pd.errors.ParserError as e:
        raise CSVError("Format CSV tidak valid (baris dengan jumlah kolom tidak konsisten). "
                       "Pastikan judul yang mengandung koma diberi tanda kutip. "
                       f"Detail: {str(e)[:150]}")
    df.columns = [str(c).strip() for c in df.columns]
    if len(df) == 0:
        raise FileKosongError("File hanya berisi header tanpa baris data.")
    return df


# --------------------------------------------------------------------------- kolom judul
def _norm(nama) -> str:
    return re.sub(r"[\s_\-]+", "", str(nama).strip().lower())


def cari_kolom_judul(df: pd.DataFrame, kolom_judul: str | None = None) -> str:
    """Tentukan kolom judul: pilihan eksplisit, atau nama umum (title, judul, headline, ...)."""
    peta = {_norm(c): c for c in df.columns}
    if kolom_judul is not None:
        if _norm(kolom_judul) in peta:
            return peta[_norm(kolom_judul)]
        raise KolomJudulTidakDitemukanError(
            f"Kolom '{kolom_judul}' tidak ada di file. Kolom yang tersedia: {list(df.columns)}")
    for alias in ALIAS_KOLOM_JUDUL:
        if _norm(alias) in peta:
            return peta[_norm(alias)]
    raise KolomJudulTidakDitemukanError(
        "Kolom judul berita tidak ditemukan. Beri nama kolom 'title' atau 'judul' "
        f"(atau pilih kolom secara manual). Kolom yang tersedia: {list(df.columns)}")


def _nama_unik(nama: str, ada) -> str:
    while nama in ada:
        nama += "_clickwise"
    return nama


# --------------------------------------------------------------------------- klasifikasi
def klasifikasi_dataframe(df: pd.DataFrame, kolom_judul: str | None = None,
                          ukuran_chunk: int = UKURAN_CHUNK, progress_callback=None,
                          maks_baris: int = MAKS_BARIS):
    """
    Klasifikasi seluruh judul pada DataFrame. Mengembalikan (df_hasil, ringkasan).
    Semua kolom & urutan baris asli dipertahankan; judul kosong tidak diprediksi tetapi tetap
    muncul dengan catatan. progress_callback(selesai, total) dipanggil tiap kelompok.
    """
    t0 = time.time()
    if df is None or len(df) == 0:
        raise FileKosongError("Tidak ada data untuk diproses.")
    if len(df) > maks_baris:
        raise TerlaluBanyakBarisError(f"File berisi {len(df):,} baris; batas maksimum {maks_baris:,} baris per file. "
                                      "Pecah file menjadi beberapa bagian.")
    kol = cari_kolom_judul(df, kolom_judul)
    judul = df[kol].fillna("").astype(str).str.strip()
    kosong = judul == ""
    if kosong.all():
        raise TidakAdaJudulValidError(f"Semua judul pada kolom '{kol}' kosong; tidak ada yang bisa diprediksi.")

    model_info = muat_model()
    punya_proba = model_info["punya_proba"]

    unik = list(dict.fromkeys(judul[~kosong]))                 # judul unik, urutan terjaga
    hasil, tanpa_kata = {}, set()
    for i in range(0, len(unik), ukuran_chunk):
        kelompok = unik[i:i + ukuran_chunk]
        for j, r in zip(kelompok, prediksi_banyak(kelompok)):
            hasil[j] = r
            if pre.preprocess_teks(j).strip() == "":
                tanpa_kata.add(j)
        if progress_callback:
            progress_callback(min(i + ukuran_chunk, len(unik)), len(unik))

    out = df.copy()
    ada = set(out.columns)
    c_label = _nama_unik("hasil_klasifikasi", ada); ada.add(c_label)
    c_skor = _nama_unik("skor_keputusan", ada); ada.add(c_skor)
    c_proba = None
    if punya_proba:
        c_proba = _nama_unik("probabilitas_clickbait", ada); ada.add(c_proba)
    c_kep = _nama_unik("tingkat_kepastian", ada); ada.add(c_kep)
    c_cat = _nama_unik("catatan", ada)

    out[c_label] = [("Tidak diprediksi" if k else hasil[j]["label"]) for j, k in zip(judul, kosong)]
    out[c_skor] = [(None if k else round(hasil[j]["skor"], 4)) for j, k in zip(judul, kosong)]
    if c_proba:
        out[c_proba] = [(None if k else round(hasil[j]["probabilitas"], 4)) for j, k in zip(judul, kosong)]
    out[c_kep] = ["" if k else hasil[j]["kepastian"] for j, k in zip(judul, kosong)]
    out[c_cat] = ["Judul kosong, tidak diprediksi" if k else
                  ("Tidak ada kata bermakna setelah preprocessing; hasil kurang dapat diandalkan" if j in tanpa_kata else "")
                  for j, k in zip(judul, kosong)]

    n_click = int((out[c_label] == "Clickbait").sum())
    n_non = int((out[c_label] == "Non-clickbait").sum())
    ringkasan = {
        "kolom_judul": kol, "total_baris": int(len(out)), "diprediksi": n_click + n_non,
        "judul_kosong": int(kosong.sum()), "judul_peringatan": int(sum(j in tanpa_kata for j in judul[~kosong])),
        "clickbait": n_click, "non_clickbait": n_non,
        "persen_clickbait": round(100 * n_click / max(n_click + n_non, 1), 2),
        "jenis_skor": model_info["info"]["jenis_skor_prediksi"],
        "kolom_hasil": {"label": c_label, "skor": c_skor, "probabilitas": c_proba, "kepastian": c_kep, "catatan": c_cat},
        "waktu_detik": round(time.time() - t0, 2),
    }
    return out, ringkasan


def df_ke_csv_bytes(df: pd.DataFrame) -> bytes:
    """DataFrame hasil -> bytes CSV (UTF-8 dengan BOM agar terbaca benar di Excel). Untuk tombol unduh."""
    return df.to_csv(index=False).encode("utf-8-sig")


def klasifikasi_csv(sumber, kolom_judul: str | None = None, path_output: str | Path | None = None,
                    progress_callback=None, maks_baris: int = MAKS_BARIS):
    """Baca CSV -> klasifikasi -> (opsional) simpan ke path_output. Mengembalikan (df_hasil, ringkasan)."""
    df = baca_csv(sumber)
    hasil, ringkasan = klasifikasi_dataframe(df, kolom_judul, progress_callback=progress_callback,
                                             maks_baris=maks_baris)
    if path_output is not None:
        Path(path_output).write_bytes(df_ke_csv_bytes(hasil))
        ringkasan["file_output"] = str(path_output)
    return hasil, ringkasan


if __name__ == "__main__":                       # python -m backend.batch_prediction input.csv output.csv
    import sys
    if len(sys.argv) != 3:
        sys.exit("Pemakaian: python -m backend.batch_prediction input.csv output.csv")
    try:
        _, r = klasifikasi_csv(sys.argv[1], path_output=sys.argv[2])
    except CSVError as e:
        sys.exit(f"Kesalahan: {e}")
    print(r)
