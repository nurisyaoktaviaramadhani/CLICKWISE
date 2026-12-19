"""
backend/preprocessing.py
Preprocessing judul berita CLICKWISE.

Isi file ini sengaja IDENTIK dengan Tahap 2 pada notebook (cleaning -> case folding ->
tokenizing -> stopword removal -> stemming Sastrawi -> TF-IDF + fitur tambahan).
Semua daftar/parameter (stopword, regex fitur, kata tanpa stemming) dibaca dari
model/preprocessing_config.json yang dihasilkan saat training, jadi tidak ditulis ulang manual.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import sparse

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "model"


# --------------------------------------------------------------------------- konfigurasi
@lru_cache(maxsize=1)
def muat_config() -> dict:
    path = MODEL_DIR / "preprocessing_config.json"
    if not path.exists():
        raise FileNotFoundError(f"File konfigurasi tidak ditemukan: {path}")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


@lru_cache(maxsize=1)
def _stopwords() -> frozenset:
    return frozenset(muat_config()["stopwords_final"])


@lru_cache(maxsize=1)
def _tanpa_stem() -> frozenset:
    return frozenset(muat_config()["kata_tanpa_stemming"])


@lru_cache(maxsize=1)
def _regex_fitur() -> dict:
    d = muat_config()["definisi_fitur"]
    return {nama: re.compile(d[nama]["regex"]) for nama in muat_config()["fitur_biner"]}


# --------------------------------------------------------------------------- stemming
@lru_cache(maxsize=1)
def _stemmer():
    from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
    return StemmerFactory().create_stemmer()


@lru_cache(maxsize=1)
def _cache_stem() -> dict:
    """
    Kamus kata -> hasil stemming dari kosakata training (model/stem_cache.json), bila ada.
    Isinya dihasilkan oleh Sastrawi yang sama, jadi hasilnya identik; fungsinya hanya mempercepat.
    Kata yang tidak ada di kamus tetap di-stem langsung oleh Sastrawi.
    """
    path = MODEL_DIR / "stem_cache.json"
    if path.exists():
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return {}


@lru_cache(maxsize=None)
def stem_kata(kata: str) -> str:
    """Stemming satu kata (di-cache). Kata di 'kata_tanpa_stemming' tidak di-stem."""
    if kata in _tanpa_stem():
        return kata
    hasil = _cache_stem().get(kata)
    return hasil if hasil is not None else _stemmer().stem(kata)


# --------------------------------------------------------------------------- teks
def bersihkan_teks(t) -> str:
    """Data cleaning (sama persis dengan Tahap 2, sel 'Data Cleaning')."""
    t = str(t)
    t = re.sub(r"<[^>]+>", " ", t)                                   # tag HTML
    t = re.sub(r"&[a-z]+;", " ", t)                                  # entitas HTML
    t = re.sub(r"https?://\S+|www\.\S+", " ", t)                     # URL
    t = re.sub(r"[@#]\w+", " ", t)                                   # mention / hashtag
    t = re.sub(r"(?<=\d)[.,](?=\d{3}(?!\d))", "", t)                 # pemisah ribuan
    t = re.sub(r"\b(rp)\.?\s*(?=\d)", r"\1 ", t, flags=re.I)         # Rp5553 -> Rp 5553
    t = re.sub(r"[^A-Za-z0-9\s]", " ", t)                            # simbol & tanda baca
    t = re.sub(r"\s+", " ", t).strip()
    return t


def preprocess_teks(judul) -> str:
    """Judul mentah -> text_final (yang dimasukkan ke TF-IDF)."""
    casefold = bersihkan_teks(judul).lower()                          # case folding
    token = casefold.split()                                          # tokenizing
    stop = _stopwords()
    token = [w for w in token if w not in stop]                       # stopword removal
    return " ".join(stem_kata(w) for w in token)                      # stemming + join


# --------------------------------------------------------------------------- fitur tambahan
def hitung_fitur_tambahan(judul) -> dict:
    """
    Fitur tambahan dihitung dari JUDUL ASLI (setelah strip), BUKAN dari teks hasil preprocessing,
    sama seperti saat training (EDA 4c & 4d di notebook).
    """
    title = str(judul).strip()
    low = title.lower()
    rx = _regex_fitur()
    return {
        "ada_angka":   bool(rx["ada_angka"].search(title)),
        "ada_tanya":   bool(rx["ada_tanya"].search(title)),
        "ada_seru":    bool(rx["ada_seru"].search(title)),
        "ada_pancing": bool(rx["ada_pancing"].search(low)),
        "ada_kutip":   bool(rx["ada_kutip"].search(title)),
        "n_char":      len(title),
        "n_word":      len(title.split()),
    }


# --------------------------------------------------------------------------- matriks fitur
def bangun_fitur(daftar_judul, tfidf, scaler):
    """
    Judul mentah -> (matriks fitur final, daftar text_final, daftar fitur tambahan).
    TF-IDF dan scaler HANYA transform (sudah di-fit pada data latih).
    Urutan kolom: TF-IDF | 5 fitur biner | n_char, n_word (terskala) -- sama dengan Tahap 2.
    """
    cfg = muat_config()
    teks = [preprocess_teks(j) for j in daftar_judul]
    fitur = [hitung_fitur_tambahan(j) for j in daftar_judul]

    teks_vec = tfidf.transform(teks)
    biner = np.array([[float(f[c]) for c in cfg["fitur_biner"]] for f in fitur])
    numerik = scaler.transform(pd.DataFrame([[f[c] for c in cfg["fitur_numerik"]] for f in fitur],
                                            columns=cfg["fitur_numerik"]))
    X = sparse.hstack([teks_vec, sparse.csr_matrix(np.hstack([biner, numerik]))]).tocsr()
    return X, teks, fitur
