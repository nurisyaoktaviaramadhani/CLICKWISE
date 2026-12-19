"""
ui/components.py
Pembangun potongan HTML (banner, kartu metrik, hasil prediksi, tabel, confusion matrix).
Semua teks dari pengguna di-escape agar aman.
"""
from __future__ import annotations

import html

from . import assets as A


def H(s: str) -> str:
    """Rapatkan HTML menjadi satu blok (Markdown streamlit rusak bila ada baris kosong / indentasi)."""
    return " ".join(line.strip() for line in s.strip().splitlines() if line.strip())


def esc(x) -> str:
    return html.escape(str(x))


# --------------------------------------------------------------------------- sidebar
def brand() -> str:
    return H(f'''<div class="cw-brand"><img src="{A.logo_uri()}" alt="CLICKWISE"/>
        <div class="nama">CLICKWISE</div>
        <div class="tag">Deteksi Clickbait pada Judul Berita Bahasa Indonesia</div></div>
        <div class="cw-divider"></div>''')


def model_aktif(nama: str) -> str:
    return H(f'''<div class="cw-divider"></div><div class="cw-model-aktif"><img src="{A.icon_uri("bolt")}"/>
        <div><div class="k">Model Aktif:</div><div class="v">{esc(nama)}</div></div></div>''')


# --------------------------------------------------------------------------- banner & header
def hero() -> str:
    chip = lambda ic, t, cls="": (f'<span class="cw-chip {cls}"><img src="{A.chip_icon_uri(ic, "#FFFFFF" if cls else "#2C3E8C")}"/>{t}</span>')
    return H(f'''<div class="cw-hero"><div class="teks">
        <h1 class="judul">CLICKWISE</h1>
        <div class="sub">Sistem Deteksi Clickbait pada Judul Berita Bahasa Indonesia</div>
        <p>Tempel satu judul berita atau unggah file CSV, dan CLICKWISE menilai apakah judulnya clickbait.
        Model dilatih pada dataset CLICK-ID dan dimuat dari file hasil training, tidak dilatih ulang saat aplikasi berjalan.</p>
        <div class="cw-chips">{chip("cloud", "TF-IDF unigram + bigram", "dark")}{chip("gear", "Support Vector Machine")}{chip("db", "Dataset CLICK-ID")}</div>
        </div><img class="art" src="{A.hero_uri()}" alt=""/></div>''')


def page_header(judul: str, sub: str) -> str:
    return H(f'''<div class="cw-pagehead"><div class="teks"><h1>{esc(judul)}</h1><p>{sub}</p></div>
        <img class="art" src="{A.logo_uri()}" alt=""/></div>''')


def section(judul: str, ikon: str) -> str:
    return H(f'''<div class="cw-section"><img class="ic" src="{A.icon_uri(ikon)}"/><h3>{esc(judul)}</h3>
        <img class="sq" src="{A.squiggle_uri()}"/></div>''')


# --------------------------------------------------------------------------- kartu metrik
def metric(ikon: str, label: str, nilai: str, tint: str = "blue", kecil: bool = False) -> str:
    return H(f'''<div class="cw-metric t-{tint}"><img src="{A.icon_uri(ikon)}"/><div><div class="lbl">{esc(label)}</div>
        <div class="val{' sm' if kecil else ''}">{esc(nilai)}</div></div></div>''')


def grid(kartu: list[str], kolom: int) -> str:
    return f'<div class="cw-grid c{kolom}">' + "".join(kartu) + "</div>"


def note_ok(teks: str) -> str:
    return f'<div class="cw-note"><img src="{A.icon_uri("check")}"/>{esc(teks)}</div>'


# --------------------------------------------------------------------------- dashboard
def cara_kerja() -> str:
    langkah = [
        ("s1", "Preprocessing", "Cleaning, case folding, tokenizing, penghapusan stopword, lalu stemming dengan Sastrawi."),
        ("s2", "Ekstraksi fitur", "TF-IDF unigram + bigram digabung 7 fitur tambahan: angka, tanda tanya/seru, kata pancingan, kutip, panjang judul."),
        ("s3", "Klasifikasi", "Model Support Vector Machine linear (LinearSVC) memisahkan judul clickbait dan non-clickbait."),
        ("s4", "Hasil & penjelasan", "Label, skor keputusan, tingkat kepastian, serta ciri dan kata yang paling berpengaruh."),
    ]
    isi = "".join(f'<div class="cw-step {c}"><div class="no">{i}</div><h5>{t}</h5><p>{d}</p></div>'
                  for i, (c, t, d) in enumerate(langkah, 1))
    return f'<div class="cw-card"><div class="cw-steps">{isi}</div></div>'


def panduan_dan_catatan(rec_click: float, jenis_skor: str) -> str:
    return H(f'''<div class="cw-twocol">
      <div class="cw-card"><h4>Cara menggunakan</h4><ol>
        <li><b>Prediksi Judul</b>: ketik satu judul berita, lihat hasil dan penjelasannya.</li>
        <li><b>Prediksi CSV</b>: unggah file CSV berisi banyak judul, lihat ringkasannya, lalu unduh hasilnya.</li>
        <li><b>Evaluasi Model</b>: lihat metrik, laporan per kelas, dan confusion matrix kedua model.</li></ol></div>
      <div class="cw-card kuning"><h4>Catatan penting</h4><ul>
        <li>Model ini <b>tidak sempurna</b>: recall kelas clickbait pada data uji <b>{rec_click:.2%}</b>, artinya sebagian judul clickbait tidak terdeteksi.</li>
        <li>Jenis skor: <b>{esc(jenis_skor)}</b>.</li>
        <li>Hasil sebaiknya dipakai sebagai alat bantu, bukan keputusan final.</li></ul></div></div>''')


def tombol_atas() -> str:
    return H('''<a class="cw-top" href="#cw-top" title="Kembali ke atas"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6"
        stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg></a>''')


# --------------------------------------------------------------------------- prediksi satu judul
def hasil_prediksi(label: str, is_click: bool, judul: str, kepastian: str) -> str:
    kelas = "click" if is_click else "non"
    ikon = "alert" if is_click else "check"
    return H(f'''<div class="cw-result {kelas}"><img src="{A.icon_uri(ikon)}"/>
        <div><div class="k">Hasil klasifikasi</div><div class="label">{esc(label)}</div>
        <div class="judul-in">&ldquo;{esc(judul)}&rdquo;</div></div>
        <span class="cw-badge">Kepastian {esc(kepastian)}</span></div>''')


def gauge(skor: float, batas: float = 1.5) -> str:
    s = max(-batas, min(batas, skor))
    pos = (s + batas) / (2 * batas) * 100
    return H(f'''<div class="cw-gauge"><div class="track"><div class="mid"></div><div class="pin" style="left:{pos:.1f}%"></div></div>
        <div class="lab"><span>&larr; Non-clickbait</span><span>batas 0</span><span>Clickbait &rarr;</span></div></div>''')


def tags(daftar: list[str], kuning: bool = False) -> str:
    if not daftar:
        return '<div class="cw-tags"><span class="cw-tag kosong">tidak ada</span></div>'
    return '<div class="cw-tags">' + "".join(f'<span class="cw-tag{" y" if kuning else ""}">{esc(t)}</span>' for t in daftar) + "</div>"


def penjelasan_card(penjelasan: str, ciri: list[str], istilah: list[str]) -> str:
    return H(f'''<div class="cw-card"><h4>Penjelasan</h4><p>{esc(penjelasan)}</p>
        <div class="cw-sub">Ciri yang terdeteksi pada judul</div>{tags(ciri)}
        <div class="cw-sub">Kata/frasa paling berpengaruh</div>{tags(istilah, True)}</div>''')


# --------------------------------------------------------------------------- CSV
def stepper(langkah: list[str]) -> str:
    return '<div class="cw-stepper">' + "".join(f'<div class="it"><b>{i}</b>{esc(t)}</div>' for i, t in enumerate(langkah, 1)) + "</div>"


def split_bar(click: int, non: int) -> str:
    total = max(click + non, 1)
    pc, pn = click / total * 100, non / total * 100
    a = f'<div class="a" style="width:{pc:.2f}%">{pc:.1f}%</div>' if click else ""
    b = f'<div class="b" style="width:{pn:.2f}%">{pn:.1f}%</div>' if non else ""
    return H(f'''<div class="cw-card"><h4>Sebaran hasil prediksi</h4><div class="cw-split">{a}{b}</div>
        <div class="cw-legend"><span><i style="background:#F27C8A"></i>Clickbait: {click:,}</span>
        <span><i style="background:#6FC38C"></i>Non-clickbait: {non:,}</span></div></div>''')


# --------------------------------------------------------------------------- evaluasi
def tabel_perbandingan(baris: list[dict], model_terbaik: str) -> str:
    kolom = [k for k in baris[0].keys() if k != "Model"]
    maks = {k: max(b[k] for b in baris) for k in kolom}
    head = "<tr><th>Model</th>" + "".join(f"<th>{esc(k)}</th>" for k in kolom) + "</tr>"
    isi = ""
    for b in baris:
        best = b["Model"] == model_terbaik
        tag = '<span class="best-tag">terbaik</span>' if best else ""
        sel = "".join(f'<td class="{"max" if b[k] == maks[k] else ""}">{b[k]:.4f}</td>' for k in kolom)
        isi += f'<tr class="{"best" if best else ""}"><td>{esc(b["Model"])}{tag}</td>{sel}</tr>'
    return f'<div class="cw-tablewrap"><table class="cw-table">{head}{isi}</table></div>'


def tabel_laporan(m: dict) -> str:
    baris = [("non-clickbait", m["per_kelas"]["non-clickbait"]), ("clickbait", m["per_kelas"]["clickbait"]),
             ("macro avg", m["macro_avg"]), ("weighted avg", m["weighted_avg"])]
    head = "<tr><th>Kelas</th><th>Precision</th><th>Recall</th><th>F1-score</th><th>Support</th></tr>"
    isi = "".join(f'<tr><td>{n}</td><td>{v["precision"]:.4f}</td><td>{v["recall"]:.4f}</td>'
                  f'<td>{v["f1-score"]:.4f}</td><td>{int(v["support"]):,}</td></tr>' for n, v in baris)
    return f'<div class="cw-tablewrap"><table class="cw-table">{head}{isi}</table></div>'


def confusion(cm: list[list[int]]) -> str:
    mx = max(max(r) for r in cm) or 1
    nama = [["TN", "FP"], ["FN", "TP"]]
    sel = ""
    for i in range(2):
        sel += f'<div class="yl">{"Non-clickbait" if i == 0 else "Clickbait"}</div>'
        for j in range(2):
            a = 0.14 + 0.82 * cm[i][j] / mx
            warna = "#FFFFFF" if a > 0.55 else "#222C66"
            sel += (f'<div class="cell" style="background:rgba(95,139,239,{a:.2f});color:{warna}">'
                    f'<div class="n">{cm[i][j]:,}</div><div class="t">{nama[i][j]}</div></div>')
    return H(f'''<div class="cw-cm"><div></div><div class="h">Non-clickbait</div><div class="h">Clickbait</div>
        {sel}<div></div><div class="xl">Prediksi</div></div>''')
