"""
CLICKWISE — Sistem Deteksi Clickbait pada Judul Berita Bahasa Indonesia (TF-IDF + SVM)

Jalankan dari folder proyek:   streamlit run streamlit_app.py
Aplikasi hanya MEMUAT model hasil training (folder model/); tidak ada training di sini.

Tampilan (CSS, ilustrasi, komponen HTML) ada di folder ui/. Logika model ada di folder backend/.
"""
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from backend import batch_prediction as bp                  # noqa: E402
from backend.prediction import muat_model, prediksi_judul   # noqa: E402
from ui import components as C                              # noqa: E402
from ui.theme import css                                    # noqa: E402

st.set_page_config(
    page_title="CLICKWISE",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown(css(), unsafe_allow_html=True)

CONTOH_JUDUL = {
    "(ketik sendiri)": "",
    "Contoh 1": "Ternyata Ini Alasan Artis Cantik Ini Mendadak Menghilang dari Layar Kaca!",
    "Contoh 2": "Pemerintah Umumkan Kenaikan Suku Bunga Acuan Bank Indonesia Menjadi 5,75 Persen",
    "Contoh 3": "Kenapa Harga Cabai Naik Terus? Begini Penjelasannya",
}
MENU = ["Dashboard", "Prediksi Judul", "Prediksi CSV", "Evaluasi Model"]


# --------------------------------------------------------------------------- memuat model
@st.cache_resource(show_spinner="Memuat model ...")
def get_model():
    return muat_model()


try:
    KOMP = get_model()
except FileNotFoundError as e:
    st.error(f"Model belum tersedia. {e}\n\nPastikan folder `model/` hasil training ada di samping "
             "`streamlit_app.py` (lihat README.md).")
    st.stop()

INFO = KOMP["info"]
BEST = INFO["metrik_model_terbaik"]
NAMA_MODEL = INFO["model_terbaik"]


def md(html_str: str):
    st.markdown(html_str, unsafe_allow_html=True)


# --------------------------------------------------------------------------- sidebar
with st.sidebar:
    md(C.brand())
    HALAMAN = st.radio("Menu", MENU, label_visibility="collapsed", key="menu")
    md(C.model_aktif(NAMA_MODEL))

md('<div id="cw-top"></div>')
md(C.tombol_atas())


# =========================================================================== DASHBOARD
def halaman_dashboard():
    md(C.hero())

    macro = BEST["macro_avg"]
    md(C.section("Performa model pada data uji", "bars"))
    md(C.grid([
        C.metric("target", "Accuracy", f"{BEST['accuracy']:.4f}", "pink"),
        C.metric("chart", "F1-score (macro)", f"{macro['f1-score']:.4f}", "blue"),
        C.metric("check", "Precision (macro)", f"{macro['precision']:.4f}", "yellow"),
        C.metric("star", "Recall (macro)", f"{macro['recall']:.4f}", "purple"),
    ], 4))
    d = INFO["ukuran_data"]
    md(C.grid([
        C.metric("calendar", "Data latih", f"{d['latih']:,}", "green"),
        C.metric("database", "Data uji", f"{d['uji']:,}", "orange"),
        C.metric("funnel", "Jumlah fitur", f"{d['jumlah_fitur_final']:,}", "blue"),
    ], 3))
    md(C.note_ok("Metrik dihitung pada data uji yang tidak dipakai saat training."))

    md(C.section("Cara kerja sistem", "bulb"))
    md(C.cara_kerja())
    md(C.panduan_dan_catatan(BEST["per_kelas"]["clickbait"]["recall"], INFO["jenis_skor_prediksi"]))

    ver_train = INFO.get("versi_library", {}).get("scikit-learn")
    import sklearn
    if ver_train and ver_train != sklearn.__version__:
        st.warning(f"Versi scikit-learn aplikasi ({sklearn.__version__}) berbeda dari versi saat training "
                   f"({ver_train}). Samakan di requirements.txt agar hasil terjamin konsisten.")


# =========================================================================== PREDIKSI SATU JUDUL
def _isi_contoh():
    st.session_state["judul_input"] = CONTOH_JUDUL[st.session_state["pilih_contoh"]]


def halaman_satu_judul():
    md(C.page_header("Prediksi Judul",
                     "Ketik atau tempel satu judul berita berbahasa Indonesia. CLICKWISE akan menilai apakah judulnya "
                     "<b>Clickbait</b> atau <b>Non-clickbait</b> beserta penjelasannya."))

    with st.container(key="card-input"):
        st.selectbox("Coba contoh judul (opsional)", list(CONTOH_JUDUL), key="pilih_contoh", on_change=_isi_contoh)
        judul = st.text_area("Judul berita", key="judul_input", height=110,
                             placeholder="Ketik atau tempel judul berita berbahasa Indonesia di sini ...")
        klik = st.button("Prediksi judul", type="primary")

    if not klik:
        return
    try:
        r = prediksi_judul(judul)
    except ValueError as e:
        st.warning(str(e))
        return

    is_click = r["label_id"] == 1
    md(C.hasil_prediksi(r["label"], is_click, judul.strip(), r["kepastian"].capitalize()))

    ada_proba = r["probabilitas"] is not None
    md(C.grid([
        C.metric("chart", "Probabilitas Clickbait" if ada_proba else "Skor keputusan SVM",
                 f"{r['probabilitas']:.1%}" if ada_proba else f"{r['skor']:+.3f}", "blue"),
        C.metric("target", "Tingkat kepastian", r["kepastian"].capitalize(), "pink"),
        C.metric("doc", "Jumlah kata", f"{len(judul.split())}", "yellow"),
    ], 3))

    if not ada_proba:
        md(C.H(f'''<div class="cw-card kecil"><h4>Posisi skor terhadap batas keputusan</h4>{C.gauge(r["skor"])}
            <p style="margin:0;font-size:.93rem;color:#5D6A9A">Skor keputusan adalah jarak ke batas pemisah SVM (positif = Clickbait,
            negatif = Non-clickbait). Ini <b>bukan probabilitas</b>; makin jauh dari 0 makin yakin. Tingkat kepastian adalah
            indikasi kasar berdasarkan jarak tersebut.</p></div>'''))
    for p in r["peringatan"]:
        st.warning(p)

    md(C.penjelasan_card(r["penjelasan"], r["ciri_terdeteksi"], r["istilah_berpengaruh"]))
    with st.expander("Detail preprocessing"):
        st.write("Teks setelah preprocessing (case folding, stopword, stemming):")
        st.code(r["teks_praproses"] or "(kosong)", language=None)


# =========================================================================== PREDIKSI CSV
TEMPLATE_CSV = ("title\nContoh judul berita pertama\nContoh judul berita kedua\n").encode("utf-8")


def halaman_csv():
    md(C.page_header("Prediksi CSV",
                     "Unggah file CSV berisi banyak judul berita. Lihat ringkasannya lalu unduh hasil klasifikasinya."))
    md(C.stepper(["Unggah file CSV", "Pilih kolom judul", "Klasifikasikan", "Unduh hasil"]))

    with st.container(key="card-upload"):
        st.write("Unggah file CSV yang memiliki kolom judul berita (mis. `title` atau `judul`).")
        st.download_button("Unduh contoh format CSV", TEMPLATE_CSV, "contoh_format.csv", "text/csv")
        f = st.file_uploader("File CSV", type=["csv"])

    if f is None:
        st.info("Belum ada file yang diunggah.")
        return
    try:
        df = bp.baca_csv(f)
    except bp.CSVError as e:
        st.error(str(e))
        return

    with st.container(key="card-pratinjau"):
        st.caption(f"{len(df):,} baris, {len(df.columns)} kolom. Pratinjau 5 baris pertama:")
        st.dataframe(df.head(5), use_container_width=True)
        try:
            otomatis = bp.cari_kolom_judul(df)
        except bp.KolomJudulTidakDitemukanError as e:
            otomatis = None
            st.warning(str(e))
        kolom = st.selectbox("Kolom judul berita", list(df.columns),
                             index=list(df.columns).index(otomatis) if otomatis else 0)
        kunci = (f.name, f.size, kolom)
        jalan = st.button("Klasifikasikan", type="primary")

    if jalan:
        bar = st.progress(0.0, text="Memproses judul ...")
        try:
            hasil, ring = bp.klasifikasi_dataframe(
                df, kolom, progress_callback=lambda a, b: bar.progress(a / b, text=f"Memproses {a:,} / {b:,} judul"))
        except bp.CSVError as e:
            bar.empty()
            st.error(str(e))
            return
        bar.empty()
        st.session_state["hasil_csv"] = (kunci, hasil, ring)

    tersimpan = st.session_state.get("hasil_csv")
    if not tersimpan or tersimpan[0] != kunci:
        return
    _, hasil, ring = tersimpan
    kh = ring["kolom_hasil"]

    md(C.section("Ringkasan hasil", "chart"))
    md(C.note_ok(f"Selesai: {ring['diprediksi']:,} judul diprediksi dalam {ring['waktu_detik']} detik."))
    md(C.grid([
        C.metric("doc", "Total baris", f"{ring['total_baris']:,}", "blue"),
        C.metric("alert", "Clickbait", f"{ring['clickbait']:,}  ({ring['persen_clickbait']}%)", "pink", kecil=True),
        C.metric("check", "Non-clickbait", f"{ring['non_clickbait']:,}", "green"),
        C.metric("pen", "Judul kosong", f"{ring['judul_kosong']:,}", "yellow"),
    ], 4))
    if ring["judul_peringatan"]:
        st.warning(f"{ring['judul_peringatan']} judul tidak memiliki kata bermakna setelah preprocessing "
                   "(lihat kolom catatan).")
    md(C.split_bar(ring["clickbait"], ring["non_clickbait"]))

    with st.container(key="card-hasil"):
        pilihan = st.multiselect("Tampilkan label", sorted(hasil[kh["label"]].unique()),
                                 default=sorted(hasil[kh["label"]].unique()))
        st.dataframe(hasil[hasil[kh["label"]].isin(pilihan)], use_container_width=True)
        st.caption(f"Kolom {kh['skor']}: {ring['jenis_skor']}.")
        st.download_button("Unduh hasil prediksi (CSV)", bp.df_ke_csv_bytes(hasil),
                           f"hasil_prediksi_{Path(f.name).stem}.csv", "text/csv", type="primary")


# =========================================================================== EVALUASI MODEL
def halaman_evaluasi():
    d = INFO["ukuran_data"]
    md(C.page_header("Evaluasi Model",
                     f"Kedua model dilatih pada {d['latih']:,} judul dan dievaluasi pada <b>{d['uji']:,} judul uji</b> dengan "
                     f"fitur yang sama. Model terbaik berdasarkan F1-score macro: <b>{C.esc(NAMA_MODEL)}</b>."))

    macro = BEST["macro_avg"]
    md(C.grid([
        C.metric("target", "Accuracy", f"{BEST['accuracy']:.4f}", "pink"),
        C.metric("chart", "F1-score (macro)", f"{macro['f1-score']:.4f}", "blue"),
        C.metric("check", "Precision (macro)", f"{macro['precision']:.4f}", "yellow"),
        C.metric("star", "Recall (macro)", f"{macro['recall']:.4f}", "purple"),
    ], 4))

    md(C.section("Perbandingan model", "bars"))
    md(f'<div class="cw-card">{C.tabel_perbandingan(INFO["tabel_perbandingan"], NAMA_MODEL)}</div>')
    selisih = INFO.get("selisih_f1_macro_dua_model")
    if selisih is not None:
        if selisih < 0.01:
            st.info(f"Selisih F1-score macro kedua model hanya {selisih:.4f}; secara praktis kinerjanya setara.")
        else:
            st.info(f"Selisih F1-score macro kedua model: {selisih:.4f}.")
    st.caption(f"Nilai C hasil cross-validation 5-fold pada data latih: {INFO['C_hasil_cv']}.")

    md(C.section("Laporan klasifikasi dan confusion matrix", "doc"))
    kolom = st.columns(len(INFO["metrik_semua_model"]))
    for kol, (nama, m) in zip(kolom, INFO["metrik_semua_model"].items()):
        with kol:
            terbaik = '<span class="best-tag" style="display:inline-block;margin-left:.5rem;padding:.1rem .6rem;' \
                      'border-radius:999px;background:#FFE9A8;color:#8A5A0B;font-size:.75rem">terbaik</span>' if nama == NAMA_MODEL else ""
            md(C.H(f'''<div class="cw-card"><h4>{C.esc(nama)}{terbaik}</h4>{C.tabel_laporan(m)}
                <p style="margin:.8rem 0 .2rem 0"><b>Accuracy:</b> {m["accuracy"]:.4f}</p>
                <div class="cw-sub">Confusion matrix</div>{C.confusion(m["confusion_matrix"])}</div>'''))
    st.caption("Confusion matrix: baris = label aktual, kolom = label prediksi. "
               "TN/FP/FN/TP dihitung dengan clickbait sebagai kelas positif.")

    gambar = BASE_DIR / "assets" / "confusion_matrix_perbandingan.png"
    if gambar.exists():
        with st.expander("Gambar confusion matrix dari notebook"):
            st.image(str(gambar), use_container_width=True)
    with st.expander("Informasi teknis model"):
        st.json({"model_terbaik": NAMA_MODEL, "parameter": INFO["parameter_model"],
                 "jenis_skor": INFO["jenis_skor_prediksi"], "versi_library": INFO.get("versi_library"),
                 "dilatih_pada": INFO.get("dilatih_pada")})


{"Dashboard": halaman_dashboard, "Prediksi Judul": halaman_satu_judul,
 "Prediksi CSV": halaman_csv, "Evaluasi Model": halaman_evaluasi}[HALAMAN]()
