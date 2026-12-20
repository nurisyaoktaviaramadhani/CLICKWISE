"""
ui/theme.py
CSS tema pastel CLICKWISE (biru lembut, kartu putih bersudut bulat).
Dipakai lewat:  st.markdown(css(), unsafe_allow_html=True)
"""
from __future__ import annotations

from urllib.parse import quote

from .assets import squiggle_uri  # noqa: F401  (tersedia bila perlu)


def _mask(path_d: str, evenodd: bool = False) -> str:
    rule = ' fill-rule="evenodd"' if evenodd else ""
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path{rule} d="{path_d}"/></svg>'
    return "url(\"data:image/svg+xml;utf8," + quote(svg) + "\")"


ICO_HOME = _mask("M12 3 2 12h3v8h5v-5h4v5h5v-8h3z")
ICO_BARS = _mask("M4 20V10h4v10zm6 0V4h4v16zm6 0v-7h4v7z")
ICO_DOC = _mask("M5 2h10l5 5v15H5V2zm9 1.5V8h4.5L14 3.5zM8 12h9v2H8v-2zm0 4h9v2H8v-2z", True)
ICO_CLIP = _mask("M9 2h6v2h4v18H5V4h4V2zm1.5 1.5v2h3v-2h-3zM8 11h8v2H8v-2zm0 4h8v2H8v-2z", True)

_CSS = r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&family=Nunito:wght@400;600;700;800;900&display=swap');

:root{
  --navy:#222C66; --navy-2:#2F3C85; --muted:#5D6A9A;
  --blue:#6C96F1; --blue-d:#4F6FD6; --blue-l:#E4ECFD; --blue-xl:#F1F5FF;
  --bg:#F6F8FE; --line:#E3E9FA;
  --green-bg:#E3F5E9; --green:#2F8F5B; --green-line:#B9E3C8;
  --red-bg:#FDE9EC; --red:#D8475E; --red-line:#F6BEC8;
  --yellow-bg:#FFF6DB; --yellow:#B7791F;
  --shadow:0 8px 24px rgba(92,120,200,.10);
}

/* ---------------------------------------------------------------- dasar */
.stApp{background:var(--bg); font-family:'Nunito',system-ui,sans-serif; color:var(--navy);}
.stApp p, .stApp label, .stApp li, .stApp input, .stApp textarea, .stApp button{font-family:'Nunito',system-ui,sans-serif;}
/* PENTING: jangan sembunyikan [data-testid="stToolbar"] secara utuh. Pada Streamlit versi baru tombol
   pembuka sidebar (stExpandSidebarButton) ada DI DALAM stToolbar, sehingga ikut hilang. Yang disembunyikan
   hanya menu/aksi/deploy di kanan atas. */
#MainMenu, footer, [data-testid="stDecoration"], [data-testid="stStatusWidget"],
[data-testid="stToolbarActions"], [data-testid="stMainMenu"], [data-testid="stAppDeployButton"], .stDeployButton{display:none !important;}
header[data-testid="stHeader"]{background:transparent;}
.block-container{padding-top:1.4rem !important; padding-bottom:4rem; max-width:1320px;}
h1,h2,h3,h4{color:var(--navy); font-family:'Nunito',sans-serif; letter-spacing:-.01em;}
::selection{background:#CFE0FF;}

/* ---------------------------------------------------------------- sidebar */
/* Tombol buka/tutup sidebar CLICKWISE.
   Nama elemen berbeda antar versi Streamlit:
   collapsedControl (lama) -> stSidebarCollapsedControl -> stExpandSidebarButton (baru, tombol buka)
   stSidebarCollapseButton (tombol tutup di dalam sidebar). Semua dicakup agar aman di lokal & Cloud. */
[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"],
[data-testid="stExpandSidebarButton"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    pointer-events: auto !important;
    z-index: 999999 !important;
}

[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarCollapsedControl"] button,
[data-testid="collapsedControl"] button,
[data-testid="stExpandSidebarButton"],
[data-testid="stExpandSidebarButton"] button {
    color: #4F6FD6 !important;
    background: #E4ECFD !important;
    border-radius: 12px !important;
}

[data-testid="stSidebarCollapseButton"] button:hover,
[data-testid="stSidebarCollapsedControl"] button:hover,
[data-testid="collapsedControl"] button:hover,
[data-testid="stExpandSidebarButton"]:hover,
[data-testid="stExpandSidebarButton"] button:hover {
    background: #D1DFFF !important;
    color: #222C66 !important;
}
section[data-testid="stSidebar"]{
  background:linear-gradient(180deg,#E2EBFD 0%,#E8EFFE 55%,#DCE6FB 100%);
  border-right:none;
}
section[data-testid="stSidebar"][aria-expanded="true"]{min-width:318px; max-width:318px;}
section[data-testid="stSidebar"]::after{
  content:""; position:absolute; left:0; right:0; bottom:0; height:190px; pointer-events:none;
  background:
    radial-gradient(ellipse 150px 95px at 22% 100%, #C9D9FA 98%, transparent 100%),
    radial-gradient(ellipse 130px 80px at 62% 108%, #D6E3FC 98%, transparent 100%),
    radial-gradient(ellipse 110px 70px at 100% 100%, #CBDAFA 98%, transparent 100%);
  opacity:.85; z-index:0;
}
[data-testid="stSidebarContent"], [data-testid="stSidebarUserContent"]{position:relative; z-index:1;}
[data-testid="stSidebarUserContent"]{padding:1.3rem 1.4rem 2rem 1.4rem;}

.cw-brand{text-align:center; padding:.2rem 0 .6rem 0;}
.cw-brand img{width:128px; height:auto; display:block; margin:0 auto .1rem auto;}
.cw-brand .nama{font-family:'Baloo 2','Nunito',sans-serif; font-weight:800; font-size:2.1rem; line-height:1; color:#232E6B; white-space:nowrap;
  letter-spacing:0; text-shadow:0 3px 0 rgba(108,150,241,.25);}
.cw-brand .tag{margin-top:.8rem; color:var(--navy-2); font-weight:600; font-size:1rem; line-height:1.45; padding:0 .4rem;}
.cw-divider{height:1px; background:linear-gradient(90deg,transparent,#C9D6F4,transparent); margin:1.1rem 0;}

/* navigasi (st.radio disulap jadi menu pil) — mendukung struktur Streamlit baru (stRadioOption) dan lama */
[data-testid="stSidebar"] [data-testid="stRadio"] > label{display:none;}
[data-testid="stSidebar"] [data-testid="stRadio"], [data-testid="stSidebar"] [data-testid="stRadioGroup"]{width:100% !important;}
[data-testid="stSidebar"] div[role="radiogroup"]{gap:.45rem; width:100%;}
[data-testid="stSidebar"] div[role="radiogroup"] > div{width:100%;}
[data-testid="stSidebar"] [data-testid="stRadioOption"], [data-testid="stSidebar"] div[role="radiogroup"] > label{
  display:flex !important; align-items:center; gap:.9rem; width:100%; box-sizing:border-box;
  padding:.8rem 1.15rem; border-radius:999px; cursor:pointer; color:#5B82E8; margin:0;
  transition:background .2s, box-shadow .2s, transform .15s;
}
[data-testid="stSidebar"] [data-testid="stRadioOption"] > div > div:first-child,
[data-testid="stSidebar"] div[role="radiogroup"] > label > div:first-child{display:none !important;}
[data-testid="stSidebar"] [data-testid="stRadioOption"]::before, [data-testid="stSidebar"] div[role="radiogroup"] > label::before{
  content:""; flex:0 0 26px; width:26px; height:26px; background:currentColor;
  -webkit-mask:var(--ico) center/contain no-repeat; mask:var(--ico) center/contain no-repeat;
}
[data-testid="stSidebar"] [data-testid="stRadioOption"] p, [data-testid="stSidebar"] div[role="radiogroup"] > label p{
  margin:0; font-weight:800; font-size:1.1rem; color:var(--navy-2); white-space:nowrap;}
[data-testid="stSidebar"] [data-testid="stRadioOption"]:hover, [data-testid="stSidebar"] div[role="radiogroup"] > label:hover{
  background:rgba(255,255,255,.65); transform:translateX(2px);}
[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"],
[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked){
  background:linear-gradient(135deg,#7FA6F5 0%,#5F8BEF 100%); color:#fff; box-shadow:0 8px 18px rgba(95,139,239,.38);}
[data-testid="stSidebar"] [data-testid="stRadioOption"][data-selected="true"] p,
[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) p{color:#fff;}
[data-testid="stSidebar"] div[role="radiogroup"] > div:nth-of-type(1) [data-testid="stRadioOption"], [data-testid="stSidebar"] div[role="radiogroup"] > label:nth-of-type(1){--ico:__ICO_HOME__;}
[data-testid="stSidebar"] div[role="radiogroup"] > div:nth-of-type(2) [data-testid="stRadioOption"], [data-testid="stSidebar"] div[role="radiogroup"] > label:nth-of-type(2){--ico:__ICO_BARS__;}
[data-testid="stSidebar"] div[role="radiogroup"] > div:nth-of-type(3) [data-testid="stRadioOption"], [data-testid="stSidebar"] div[role="radiogroup"] > label:nth-of-type(3){--ico:__ICO_DOC__;}
[data-testid="stSidebar"] div[role="radiogroup"] > div:nth-of-type(4) [data-testid="stRadioOption"], [data-testid="stSidebar"] div[role="radiogroup"] > label:nth-of-type(4){--ico:__ICO_CLIP__;}

.cw-model-aktif{display:flex; align-items:center; gap:.8rem; padding:.95rem 1.1rem; border-radius:22px;
  background:rgba(255,255,255,.55); border:1.5px solid #CBD9F7; box-shadow:0 6px 16px rgba(92,120,200,.08);}
.cw-model-aktif img{width:30px; height:30px; flex:0 0 30px;}
.cw-model-aktif .k{font-size:.9rem; color:var(--navy-2); font-weight:600; line-height:1.2;}
.cw-model-aktif .v{font-size:1.02rem; color:var(--navy); font-weight:900; line-height:1.3;}

/* ---------------------------------------------------------------- banner / header halaman */
.cw-hero{position:relative; overflow:hidden; border-radius:40px; padding:2.1rem 2.6rem 2rem 2.6rem; margin-bottom:1.6rem;
  background:radial-gradient(ellipse at 85% 10%, #E4EEFF 0%, transparent 55%), linear-gradient(135deg,#DCE8FE 0%,#C9DAFB 100%);
  box-shadow:0 14px 34px rgba(92,120,200,.14); min-height:330px;}
.cw-hero::after{content:""; position:absolute; left:-4%; right:-4%; bottom:-70px; height:120px; border-radius:50%;
  background:rgba(255,255,255,.35); pointer-events:none;}
.cw-hero .teks{position:relative; z-index:2; width:63%;}
.cw-hero .judul{font-family:'Baloo 2','Nunito',sans-serif; font-weight:800; font-size:4.3rem; line-height:1; color:#232E6B;
  letter-spacing:.01em; text-shadow:0 4px 0 rgba(255,255,255,.55); margin:0;}
.cw-hero .sub{display:inline-block; margin:.7rem 0 1rem 0; padding:.45rem 1.1rem; border-radius:999px;
  background:rgba(159,185,244,.55); color:#232E6B; font-weight:800; font-size:1.18rem;}
.cw-hero p{color:var(--navy); font-size:1.08rem; line-height:1.6; font-weight:600; margin:0 0 1.2rem 0;}
.cw-hero .art{position:absolute; right:1.5%; top:50%; transform:translateY(-52%); height:92%; width:auto; max-width:40%; z-index:1;}
.cw-chips{display:flex; flex-wrap:wrap; gap:.7rem;}
.cw-chip{display:inline-flex; align-items:center; gap:.5rem; padding:.55rem 1.1rem; border-radius:999px; font-weight:800; font-size:.95rem;
  border:1.5px solid #6F86C9; color:#2C3E8C; background:rgba(255,255,255,.28);}
.cw-chip img{width:20px; height:20px;}
.cw-chip.dark{background:#4E64A8; border-color:#4E64A8; color:#fff; box-shadow:0 6px 14px rgba(78,100,168,.35);}

.cw-pagehead{position:relative; overflow:hidden; border-radius:34px; padding:1.7rem 2.2rem; margin-bottom:1.5rem; min-height:150px;
  background:radial-gradient(ellipse at 90% 0%, #E8F0FF 0%, transparent 55%), linear-gradient(135deg,#DCE8FE 0%,#CBDBFB 100%);
  box-shadow:0 12px 28px rgba(92,120,200,.12);}
.cw-pagehead .teks{position:relative; z-index:2; max-width:72%;}
.cw-pagehead h1{font-family:'Baloo 2','Nunito',sans-serif; font-weight:800; font-size:2.5rem; line-height:1.05; margin:0 0 .45rem 0; color:#232E6B; padding:0;}
.cw-pagehead p{margin:0; color:var(--navy); font-weight:600; font-size:1.03rem; line-height:1.55;}
.cw-pagehead img.art{position:absolute; right:2.2rem; top:50%; transform:translateY(-50%); height:125px; width:auto; z-index:1;}
.cw-pagehead::after{content:""; position:absolute; right:-40px; bottom:-60px; width:260px; height:120px; border-radius:50%; background:rgba(255,255,255,.35);}

/* ---------------------------------------------------------------- judul seksi */
.cw-section{display:flex; align-items:center; gap:.7rem; margin:1.4rem 0 .9rem 0;}
.cw-section img.ic{width:34px; height:34px;}
.cw-section h3{margin:0; padding:0; font-size:1.65rem; font-weight:900; color:#232E6B;}
.cw-section img.sq{width:64px; height:16px; margin-top:.5rem;}

/* ---------------------------------------------------------------- kartu metrik */
.cw-grid{display:grid; gap:1.1rem; margin-bottom:1.1rem;}
.cw-grid.c4{grid-template-columns:repeat(4,1fr);} .cw-grid.c3{grid-template-columns:repeat(3,1fr);} .cw-grid.c2{grid-template-columns:repeat(2,1fr);}
.cw-metric{position:relative; overflow:hidden; display:flex; align-items:center; gap:1rem; padding:1.1rem 1.4rem; min-height:98px;
  background:#fff; border:1px solid var(--line); border-radius:24px; box-shadow:var(--shadow);}
.cw-metric img{width:56px; height:56px; flex:0 0 56px; z-index:1;}
.cw-metric .lbl{font-size:1.02rem; font-weight:700; color:var(--navy-2); line-height:1.2;}
.cw-metric .val{font-size:2.15rem; font-weight:900; color:var(--navy); line-height:1.15; font-variant-numeric:tabular-nums;}
.cw-metric .val.sm{font-size:1.6rem;}
.cw-metric > div{z-index:1;}
.cw-metric::after{content:""; position:absolute; right:-22px; bottom:-30px; width:130px; height:70px; border-radius:60px 60px 0 0;
  background:var(--tint,#DCE6FC); opacity:.8;}
.cw-metric.t-blue{--tint:#D6E3FC;} .cw-metric.t-green{--tint:#DDF1E3;} .cw-metric.t-yellow{--tint:#FFEFC6;}
.cw-metric.t-purple{--tint:#E6DCF8;} .cw-metric.t-orange{--tint:#FFE2CB;} .cw-metric.t-pink{--tint:#FBDCE3;}

.cw-note{display:inline-flex; align-items:center; gap:.6rem; padding:.55rem 1.1rem; border-radius:999px; font-weight:700; font-size:.98rem;
  background:var(--green-bg); color:#2D5B44; margin:.2rem 0 1rem 0;}
.cw-note img{width:22px; height:22px;}

/* ---------------------------------------------------------------- kartu umum */
.cw-card{background:#fff; border:1px solid var(--line); border-radius:28px; padding:1.5rem 1.7rem; box-shadow:var(--shadow); margin-bottom:1.2rem;}
.cw-card h4{margin:0 0 .6rem 0; padding:0 !important; font-size:1.25rem; font-weight:900;}
.cw-card p, .cw-card li{color:var(--navy); font-size:1.02rem; line-height:1.6; font-weight:600;}
.cw-card ul, .cw-card ol{margin:.3rem 0 0 0; padding-left:1.3rem;}
.cw-card.kuning{background:#FFFBEA; border-color:#F6E6AC;}
.cw-card.kecil{padding:1.2rem 1.4rem;}

.cw-steps{display:grid; grid-template-columns:repeat(4,1fr); gap:1.1rem; margin-top:.4rem;}
.cw-step{border-radius:24px; padding:1.2rem 1.25rem; position:relative; border:1px solid rgba(0,0,0,.03);}
.cw-step .no{width:36px; height:36px; border-radius:50%; background:#fff; color:var(--navy); font-weight:900; display:flex; align-items:center;
  justify-content:center; box-shadow:0 4px 10px rgba(80,100,170,.15); margin-bottom:.7rem;}
.cw-step h5{margin:0 0 .35rem 0; padding:0 !important; font-size:1.12rem; font-weight:900; color:var(--navy);}
.cw-step p{margin:0; font-size:.95rem; line-height:1.5; font-weight:600; color:var(--navy-2);}
.cw-step.s1{background:#E4ECFD;} .cw-step.s2{background:#DDF3E4;} .cw-step.s3{background:#FFF1CF;} .cw-step.s4{background:#FBE3E9;}

.cw-twocol{display:grid; grid-template-columns:1.1fr 1fr; gap:1.1rem;}

/* ---------------------------------------------------------------- hasil prediksi */
.cw-result{display:flex; align-items:center; gap:1.2rem; padding:1.3rem 1.6rem; border-radius:28px; margin:.4rem 0 1.1rem 0; border:1.5px solid; box-shadow:var(--shadow);}
.cw-result.click{background:linear-gradient(135deg,#FFEEF1,#FDE2E7); border-color:var(--red-line);}
.cw-result.non{background:linear-gradient(135deg,#E9F8EE,#DDF3E5); border-color:var(--green-line);}
.cw-result img{width:70px; height:70px; flex:0 0 70px;}
.cw-result .k{font-size:.95rem; font-weight:700; color:var(--muted);}
.cw-result .label{font-family:'Baloo 2','Nunito',sans-serif; font-size:2.5rem; font-weight:800; line-height:1.1;}
.cw-result.click .label{color:var(--red);} .cw-result.non .label{color:var(--green);}
.cw-result .judul-in{margin-top:.2rem; font-weight:700; color:var(--navy-2); font-size:1rem; line-height:1.45;}
.cw-badge{margin-left:auto; padding:.5rem 1.1rem; border-radius:999px; font-weight:900; font-size:.95rem; white-space:nowrap; background:#fff; border:1.5px solid;}
.cw-result.click .cw-badge{color:var(--red); border-color:var(--red-line);}
.cw-result.non .cw-badge{color:var(--green); border-color:var(--green-line);}

.cw-gauge{margin:.2rem 0 1rem 0;}
.cw-gauge .track{position:relative; height:16px; border-radius:999px; background:linear-gradient(90deg,#9ADBB4 0%,#E9EEFB 50%,#F5A3B1 100%); border:1px solid #DCE4F8;}
.cw-gauge .mid{position:absolute; left:50%; top:-5px; width:2px; height:26px; background:#9AA9D6; border-radius:2px;}
.cw-gauge .pin{position:absolute; top:50%; width:26px; height:26px; border-radius:50%; background:#fff; border:5px solid var(--blue-d);
  transform:translate(-50%,-50%); box-shadow:0 4px 10px rgba(60,90,190,.35);}
.cw-gauge .lab{display:flex; justify-content:space-between; font-size:.88rem; font-weight:800; margin-top:.55rem; color:var(--muted);}

.cw-tags{display:flex; flex-wrap:wrap; gap:.5rem; margin:.2rem 0 .5rem 0;}
.cw-tag{padding:.35rem .85rem; border-radius:999px; background:var(--blue-l); color:var(--navy-2); font-weight:800; font-size:.92rem;}
.cw-tag.y{background:#FFF0C7; color:#8A5A0B;} .cw-tag.kosong{background:#F0F3FA; color:#8A96BE;}
.cw-sub{font-size:.9rem; font-weight:800; color:var(--muted); margin:.7rem 0 .3rem 0;}

/* ---------------------------------------------------------------- langkah (stepper) */
.cw-stepper{display:flex; gap:.7rem; flex-wrap:wrap; margin:0 0 1.2rem 0;}
.cw-stepper .it{display:flex; align-items:center; gap:.6rem; padding:.5rem 1rem .5rem .55rem; border-radius:999px; background:#fff; border:1px solid var(--line);
  font-weight:800; color:var(--navy-2); font-size:.96rem; box-shadow:0 4px 10px rgba(92,120,200,.06);}
.cw-stepper .it b{width:28px; height:28px; border-radius:50%; background:linear-gradient(135deg,#7FA6F5,#5F8BEF); color:#fff; display:flex; align-items:center; justify-content:center; font-size:.9rem;}

.cw-split{display:flex; height:30px; border-radius:999px; overflow:hidden; background:#EEF2FC; margin:.3rem 0 .6rem 0; border:1px solid var(--line);}
.cw-split .a{background:linear-gradient(90deg,#F5A3B1,#F27C8A); display:flex; align-items:center; justify-content:center; color:#fff; font-weight:900; font-size:.88rem;}
.cw-split .b{background:linear-gradient(90deg,#8ED3AA,#6FC38C); display:flex; align-items:center; justify-content:center; color:#fff; font-weight:900; font-size:.88rem;}
.cw-legend{display:flex; gap:1.4rem; font-weight:800; font-size:.92rem; color:var(--navy-2);}
.cw-legend i{display:inline-block; width:12px; height:12px; border-radius:50%; margin-right:.4rem;}

/* ---------------------------------------------------------------- tabel & confusion matrix */
table.cw-table{width:100%; border-collapse:separate; border-spacing:0; font-size:1rem; overflow:hidden; border-radius:18px; border:1px solid var(--line);}
table.cw-table th{background:var(--blue-l); color:var(--navy); font-weight:900; text-align:right; padding:.75rem 1rem; font-size:.92rem; white-space:nowrap;}
table.cw-table td{padding:.75rem 1rem; text-align:right; font-weight:700; border-top:1px solid #EEF2FC; font-variant-numeric:tabular-nums; color:var(--navy);}
table.cw-table th:first-child, table.cw-table td:first-child{text-align:left;}
table.cw-table tr.best td{background:#F3F8FF; font-weight:900;}
table.cw-table td .best-tag{display:inline-block; margin-left:.5rem; padding:.1rem .6rem; border-radius:999px; background:#FFE9A8; color:#8A5A0B; font-size:.75rem; font-weight:900;}
table.cw-table td.max{color:#2F8F5B; font-weight:900;}
.cw-tablewrap{overflow-x:auto;}

.cw-cm{display:grid; grid-template-columns:auto 1fr 1fr; grid-template-rows:auto 1fr 1fr auto; gap:.5rem; align-items:stretch; max-width:440px; margin:.4rem auto 0 auto;}
.cw-cm .h{font-size:.85rem; font-weight:800; color:var(--muted); text-align:center; align-self:center;}
.cw-cm .yl{writing-mode:vertical-rl; transform:rotate(180deg); text-align:center; font-weight:800; font-size:.88rem; color:var(--muted); align-self:center; justify-self:center;}
.cw-cm .cell{border-radius:18px; padding:1rem .4rem; text-align:center; min-height:96px; display:flex; flex-direction:column; align-items:center; justify-content:center;}
.cw-cm .cell .n{font-size:1.9rem; font-weight:900; line-height:1.1;}
.cw-cm .cell .t{font-size:.78rem; font-weight:800; opacity:.85; margin-top:.15rem;}
.cw-cm .xl{grid-column:2 / span 2; text-align:center; font-weight:800; font-size:.88rem; color:var(--muted);}

/* ---------------------------------------------------------------- widget Streamlit */
[class*="st-key-card"]{background:#fff; border:1px solid var(--line); border-radius:28px; padding:1.5rem 1.7rem; box-shadow:var(--shadow); margin-bottom:1.2rem;}
[data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] label{font-weight:800 !important; color:var(--navy) !important; font-size:1rem !important;}
[data-testid="stTextArea"] textarea, [data-testid="stTextInput"] input{
  border-radius:20px !important; border:1.5px solid #CFDBF7 !important; background:#F6F9FF !important; color:var(--navy) !important; font-weight:600; font-size:1.05rem;}
[data-testid="stTextArea"] textarea:focus{border-color:var(--blue) !important; box-shadow:0 0 0 3px rgba(108,150,241,.22) !important;}
[data-testid="stTextArea"] > div > div, [data-testid="stTextArea"] [data-baseweb="textarea"], [data-testid="stTextArea"] [data-baseweb="base-input"]{
  border-radius:20px !important; background:#F6F9FF !important; border:none !important;}
[data-testid="stSelectbox"] [data-baseweb="select"] > div{border-radius:999px !important; border:1.5px solid #CFDBF7 !important; background:#F6F9FF !important; font-weight:700; min-height:48px;}
[data-testid="stMultiSelect"] [data-baseweb="select"] > div{border-radius:20px !important; border:1.5px solid #CFDBF7 !important; background:#F6F9FF !important;}
[data-testid="stMultiSelect"] span[data-baseweb="tag"]{background:var(--blue-l) !important; color:var(--navy-2) !important; border-radius:999px !important; font-weight:800;}

.stButton > button, .stDownloadButton > button{
  border-radius:999px; padding:.65rem 1.7rem; font-weight:900; font-size:1.02rem; border:1.5px solid #BFD0F6; background:#fff; color:var(--navy-2);
  transition:transform .15s, box-shadow .2s;}
.stButton > button:hover, .stDownloadButton > button:hover{border-color:var(--blue); color:var(--blue-d); transform:translateY(-1px);}
.stButton > button[kind="primary"], .stDownloadButton > button[kind="primary"],
button[data-testid="stBaseButton-primary"]{
  background:linear-gradient(135deg,#7FA6F5 0%,#5F8BEF 100%) !important; color:#fff !important; border:none !important; box-shadow:0 8px 18px rgba(95,139,239,.38);}
.stButton > button[kind="primary"]:hover, button[data-testid="stBaseButton-primary"]:hover{box-shadow:0 12px 22px rgba(95,139,239,.45); color:#fff !important;}
.stButton > button[kind="primary"] p, button[data-testid="stBaseButton-primary"] p{color:#fff !important;}

[data-testid="stFileUploader"] section, [data-testid="stFileUploaderDropzone"]{
  border:2.5px dashed #9DB6EE !important; background:linear-gradient(135deg,#F3F7FF,#EAF1FF) !important; border-radius:26px !important; padding:1.6rem !important;}
[data-testid="stFileUploader"] small{color:var(--muted) !important; font-weight:700;}
[data-testid="stFileUploader"] button{border-radius:999px !important; font-weight:800; border:1.5px solid #9DB6EE !important; background:#fff !important; color:var(--navy-2) !important;}

[data-testid="stDataFrame"]{border-radius:20px; overflow:hidden; border:1px solid var(--line); box-shadow:0 4px 14px rgba(92,120,200,.07);}
[data-testid="stExpander"]{border:1px solid var(--line) !important; border-radius:22px !important; background:#fff; box-shadow:0 4px 14px rgba(92,120,200,.06); overflow:hidden;}
[data-testid="stExpander"] summary{font-weight:800; color:var(--navy);}
[data-testid="stAlert"]{border-radius:20px; border:none; font-weight:600;}
[data-testid="stAlertContainer"]{border-radius:20px;}
[data-testid="stProgress"] > div > div > div > div{background:linear-gradient(90deg,#7FA6F5,#5F8BEF);}
[data-testid="stProgress"] > div > div > div{background:#E3EAFB; border-radius:999px;}
.stCaption, [data-testid="stCaptionContainer"]{color:var(--muted) !important; font-weight:600;}
code{background:#EEF3FF !important; color:var(--navy-2) !important; border-radius:8px;}

/* tombol kembali ke atas */
.cw-top{position:fixed; right:30px; bottom:30px; width:56px; height:56px; border-radius:50%; z-index:999;
  background:linear-gradient(135deg,#7FA6F5,#4F7BE8); display:flex; align-items:center; justify-content:center; box-shadow:0 10px 22px rgba(79,123,232,.5);
  transition:transform .2s; text-decoration:none !important;}
.cw-top:hover{transform:translateY(-3px);}
.cw-top svg{width:26px; height:26px;}

/* ---------------------------------------------------------------- responsif */
@media (max-width: 1100px){
  .cw-grid.c4{grid-template-columns:repeat(2,1fr);} .cw-steps{grid-template-columns:repeat(2,1fr);} .cw-twocol{grid-template-columns:1fr;}
  .cw-hero .teks{width:100%;} .cw-hero .art{display:none;} .cw-hero .judul{font-size:3.2rem;}
}
@media (max-width: 700px){
  .cw-grid.c4, .cw-grid.c3, .cw-grid.c2, .cw-steps{grid-template-columns:1fr;}
  .cw-pagehead .teks{max-width:100%;} .cw-pagehead img.art{display:none;}
  .cw-result{flex-wrap:wrap;} .cw-badge{margin-left:0;}
}
</style>
"""


def css() -> str:
    return (_CSS.replace("__ICO_HOME__", ICO_HOME).replace("__ICO_BARS__", ICO_BARS)
            .replace("__ICO_DOC__", ICO_DOC).replace("__ICO_CLIP__", ICO_CLIP))
