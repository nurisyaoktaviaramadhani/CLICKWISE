"""
ui/assets.py
Ilustrasi robot + ikon dalam bentuk SVG (dibuat dengan kode, tanpa file gambar tambahan).

Ingin memakai gambar sendiri? Taruh file di folder assets/ dengan nama:
    assets/robot_logo.png   -> logo robot di sidebar & header halaman
    assets/robot_hero.png   -> ilustrasi besar di banner Dashboard
Bila file itu ada, otomatis dipakai menggantikan SVG bawaan.
"""
from __future__ import annotations

import base64
import math
from pathlib import Path

ASSET_DIR = Path(__file__).resolve().parent.parent / "assets"

NAVY = "#2C3E8C"


def svg_uri(svg: str) -> str:
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("ascii")


def _png_uri(nama: str) -> str | None:
    p = ASSET_DIR / nama
    if p.exists():
        return "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode("ascii")
    return None


def _star(cx, cy, r, fill="#FFC857", stroke="#F2A93B", rot=0.0):
    pts = []
    for i in range(10):
        ang = math.pi / 5 * i - math.pi / 2 + math.radians(rot)
        rad = r if i % 2 == 0 else r * 0.48
        pts.append(f"{cx + rad * math.cos(ang):.1f},{cy + rad * math.sin(ang):.1f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="2.5" stroke-linejoin="round"/>')


# --------------------------------------------------------------------------- robot kecil (logo)
def _logo_svg() -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 200">
<defs>
<linearGradient id="h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D9E5FF"/></linearGradient>
<linearGradient id="e" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8DB1F8"/><stop offset="1" stop-color="#4C76DF"/></linearGradient>
</defs>
<ellipse cx="100" cy="190" rx="48" ry="6" fill="#AFC1EE" opacity=".45"/>
<line x1="100" y1="30" x2="100" y2="48" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/>
<circle cx="100" cy="24" r="9" fill="url(#e)" stroke="{NAVY}" stroke-width="5"/>
<rect x="20" y="92" width="28" height="58" rx="14" fill="url(#e)" stroke="{NAVY}" stroke-width="5"/>
<rect x="152" y="92" width="28" height="58" rx="14" fill="url(#e)" stroke="{NAVY}" stroke-width="5"/>
<rect x="34" y="44" width="132" height="134" rx="52" fill="url(#h)" stroke="{NAVY}" stroke-width="5"/>
<rect x="50" y="76" width="100" height="68" rx="32" fill="#1F2A5C"/>
<path d="M66 108 q11 -13 22 0" stroke="#A9C6FF" fill="none" stroke-width="6" stroke-linecap="round"/>
<path d="M112 108 q11 -13 22 0" stroke="#A9C6FF" fill="none" stroke-width="6" stroke-linecap="round"/>
<ellipse cx="66" cy="124" rx="9" ry="5.5" fill="#FF9DB8"/>
<ellipse cx="134" cy="124" rx="9" ry="5.5" fill="#FF9DB8"/>
<path d="M89 121 q11 13 22 0 z" fill="#FF8AA8" stroke="#FF8AA8" stroke-width="3" stroke-linejoin="round"/>
<path d="M152 34 l13 -11 M160 48 l17 -5 M146 20 l4 -13" stroke="#FFC857" stroke-width="5" stroke-linecap="round" fill="none"/>
</svg>'''


# --------------------------------------------------------------------------- robot besar (banner)
def _hero_svg() -> str:
    stars = (_star(52, 78, 15) + _star(446, 96, 15) + _star(24, 196, 10) + _star(452, 318, 13))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 370">
<defs>
<linearGradient id="hd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E2EBFF"/></linearGradient>
<linearGradient id="bl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#93B5F9"/><stop offset="1" stop-color="#4C76DF"/></linearGradient>
<radialGradient id="lens" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="#F2F7FF" stop-opacity=".95"/><stop offset="1" stop-color="#9DBDF8" stop-opacity=".8"/></radialGradient>
</defs>
<g fill="#C3D5FA"><ellipse cx="300" cy="352" rx="190" ry="30"/><circle cx="378" cy="322" r="38"/><circle cx="290" cy="334" r="30"/></g>
<g fill="#D9E5FD"><circle cx="330" cy="338" r="34"/><ellipse cx="190" cy="356" rx="120" ry="20"/></g>
<path d="M18 134 Q70 26 196 66" stroke="#9DB6EE" stroke-width="3" fill="none" stroke-dasharray="3 9" stroke-linecap="round"/>
<path d="M318 40 Q372 16 420 54" stroke="#9DB6EE" stroke-width="3" fill="none" stroke-dasharray="3 9" stroke-linecap="round"/>
<path d="M404 18 q22 -8 30 8 q-14 14 -34 6 q-8 -10 4 -14z" fill="none" stroke="#A9BFF0" stroke-width="3"/>
<polygon points="378,40 430,58 392,78" fill="#FFE08A" stroke="#F3B544" stroke-width="3" stroke-linejoin="round"/>
<polygon points="412,92 456,108 420,122" fill="#FFE08A" stroke="#F3B544" stroke-width="3" stroke-linejoin="round"/>
<g transform="rotate(9 392 232)">
<rect x="322" y="150" width="148" height="152" rx="14" fill="#FFFFFF" stroke="#C5D3F3" stroke-width="3"/>
<text x="336" y="190" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="30" fill="#5B82E8" stroke="#3E5FBF" stroke-width="1">NEWS</text>
<rect x="336" y="208" width="54" height="50" rx="7" fill="#B7C9F1"/>
<rect x="400" y="210" width="56" height="8" rx="4" fill="#CBD8F6"/><rect x="400" y="226" width="56" height="8" rx="4" fill="#CBD8F6"/><rect x="400" y="242" width="56" height="8" rx="4" fill="#CBD8F6"/>
<rect x="336" y="268" width="120" height="8" rx="4" fill="#CBD8F6"/><rect x="336" y="284" width="90" height="8" rx="4" fill="#CBD8F6"/>
</g>
<ellipse cx="210" cy="272" rx="66" ry="50" fill="url(#hd)" stroke="{NAVY}" stroke-width="5"/>
<ellipse cx="210" cy="262" rx="30" ry="22" fill="#E4ECFF" opacity=".8"/>
<circle cx="296" cy="256" r="13" fill="#FFFFFF" stroke="{NAVY}" stroke-width="5"/>
<line x1="210" y1="64" x2="210" y2="42" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/>
<circle cx="210" cy="32" r="12" fill="url(#bl)" stroke="{NAVY}" stroke-width="5"/>
<rect x="106" y="102" width="30" height="76" rx="15" fill="url(#bl)" stroke="{NAVY}" stroke-width="5"/>
<rect x="284" y="102" width="30" height="76" rx="15" fill="url(#bl)" stroke="{NAVY}" stroke-width="5"/>
<rect x="122" y="62" width="176" height="146" rx="64" fill="url(#hd)" stroke="{NAVY}" stroke-width="5"/>
<path d="M164 138 q15 -20 30 0" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M226 138 q15 -20 30 0" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/>
<ellipse cx="158" cy="158" rx="13" ry="8" fill="#FFA9C0"/>
<ellipse cx="262" cy="158" rx="13" ry="8" fill="#FFA9C0"/>
<path d="M194 152 q16 34 32 0 z" fill="#E8486F" stroke="{NAVY}" stroke-width="4" stroke-linejoin="round"/>
<path d="M203 166 q7 7 14 0 q-7 -4 -14 0z" fill="#FF9DB5"/>
<line x1="150" y1="262" x2="104" y2="262" stroke="{NAVY}" stroke-width="24" stroke-linecap="round"/>
<line x1="150" y1="262" x2="104" y2="262" stroke="#F2F6FF" stroke-width="14" stroke-linecap="round"/>
<line x1="62" y1="292" x2="38" y2="332" stroke="{NAVY}" stroke-width="18" stroke-linecap="round"/>
<line x1="62" y1="292" x2="38" y2="332" stroke="#5B82E8" stroke-width="9" stroke-linecap="round"/>
<circle cx="82" cy="246" r="48" fill="url(#lens)" stroke="{NAVY}" stroke-width="5"/>
<circle cx="82" cy="246" r="42" fill="none" stroke="url(#bl)" stroke-width="12"/>
<circle cx="82" cy="246" r="35" fill="none" stroke="{NAVY}" stroke-width="3" opacity=".55"/>
<path d="M58 232 q8 -18 28 -18" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"/>
<circle cx="112" cy="262" r="12" fill="#FFFFFF" stroke="{NAVY}" stroke-width="5"/>
{stars}
</svg>'''


def logo_uri() -> str:
    return _png_uri("robot_logo.png") or svg_uri(_logo_svg())


def hero_uri() -> str:
    return _png_uri("robot_hero.png") or svg_uri(_hero_svg())


# --------------------------------------------------------------------------- ikon berwarna (kartu)
def _wrap(inner: str) -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">{inner}</svg>'


ICONS = {
    "target": _wrap('<circle cx="30" cy="34" r="24" fill="#F27C8A"/><circle cx="30" cy="34" r="17" fill="#FFF"/>'
                    '<circle cx="30" cy="34" r="11" fill="#F27C8A"/><circle cx="30" cy="34" r="5" fill="#FFF"/>'
                    '<line x1="32" y1="32" x2="52" y2="10" stroke="#8C6B5A" stroke-width="3.5" stroke-linecap="round"/>'
                    '<path d="M48 8 l8 2 -2 8z" fill="#F4A03A"/>'),
    "chart": _wrap('<rect x="6" y="38" width="10" height="18" rx="2" fill="#7FA5F5"/><rect x="20" y="28" width="10" height="28" rx="2" fill="#5F8BEF"/>'
                   '<rect x="34" y="34" width="10" height="22" rx="2" fill="#7FA5F5"/><rect x="48" y="18" width="10" height="38" rx="2" fill="#4C76DF"/>'
                   '<polyline points="8,30 22,20 36,26 54,8" fill="none" stroke="#3B5FC9" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
                   '<path d="M46 6 h10 v10" fill="none" stroke="#3B5FC9" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'),
    "check": _wrap('<circle cx="32" cy="32" r="26" fill="#6FC38C"/><path d="M19 33 l9 9 17 -19" fill="none" stroke="#FFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'),
    "star": _wrap('<polygon points="32,5 39.5,23 59,24.5 44,37 48.8,56 32,45.7 15.2,56 20,37 5,24.5 24.5,23" fill="#FFC53D" stroke="#F2A93B" stroke-width="3" stroke-linejoin="round"/>'),
    "calendar": _wrap('<rect x="6" y="12" width="52" height="46" rx="9" fill="#EAF1FF" stroke="#7FA5F5" stroke-width="3"/>'
                      '<path d="M6 21a9 9 0 0 1 9 -9h34a9 9 0 0 1 9 9v7H6z" fill="#5F8BEF"/>'
                      '<rect x="16" y="6" width="5" height="12" rx="2.5" fill="#3B5FC9"/><rect x="43" y="6" width="5" height="12" rx="2.5" fill="#3B5FC9"/>'
                      '<g fill="#7FA5F5"><rect x="14" y="34" width="8" height="7" rx="2"/><rect x="28" y="34" width="8" height="7" rx="2"/><rect x="42" y="34" width="8" height="7" rx="2"/>'
                      '<rect x="14" y="45" width="8" height="7" rx="2"/><rect x="28" y="45" width="8" height="7" rx="2"/></g>'),
    "database": _wrap('<path d="M10 14v36c0 5 9 9 22 9s22 -4 22 -9V14z" fill="#8DB1F8"/><ellipse cx="32" cy="14" rx="22" ry="9" fill="#BCD2FB"/>'
                      '<path d="M10 26c0 5 9 9 22 9s22 -4 22 -9M10 38c0 5 9 9 22 9s22 -4 22 -9" fill="none" stroke="#5F8BEF" stroke-width="3"/>'),
    "funnel": _wrap('<path d="M6 10h52L38 33v19l-12 6V33z" fill="#6F9AF4" stroke="#4C76DF" stroke-width="3" stroke-linejoin="round"/>'
                    '<ellipse cx="32" cy="10" rx="26" ry="5" fill="#A9C5FA"/>'),
    "bulb": _wrap('<path d="M32 6a18 18 0 0 0 -10 33c2 2 3 4 3 7h14c0 -3 1 -5 3 -7A18 18 0 0 0 32 6z" fill="#FFD76A" stroke="#F2A93B" stroke-width="3"/>'
                  '<rect x="25" y="48" width="14" height="5" rx="2.5" fill="#8DA2D8"/><rect x="27" y="55" width="10" height="4" rx="2" fill="#8DA2D8"/>'
                  '<path d="M26 20 q3 -5 8 -4" stroke="#FFF" stroke-width="3" fill="none" stroke-linecap="round"/>'),
    "bars": _wrap('<rect x="8" y="30" width="12" height="28" rx="3" fill="#8DB1F8" stroke="#4C76DF" stroke-width="3"/>'
                  '<rect x="26" y="8" width="12" height="50" rx="3" fill="#6F9AF4" stroke="#4C76DF" stroke-width="3"/>'
                  '<rect x="44" y="22" width="12" height="36" rx="3" fill="#8DB1F8" stroke="#4C76DF" stroke-width="3"/>'),
    "bolt": _wrap('<path d="M38 4 12 36h16l-4 24 28 -34H35z" fill="#FFC53D" stroke="#F2A93B" stroke-width="3" stroke-linejoin="round"/>'),
    "alert": _wrap('<circle cx="32" cy="32" r="26" fill="#F27C8A"/><rect x="29" y="16" width="6" height="22" rx="3" fill="#FFF"/><circle cx="32" cy="46" r="3.6" fill="#FFF"/>'),
    "doc": _wrap('<path d="M14 6h25l13 13v39H14z" fill="#EAF1FF" stroke="#7FA5F5" stroke-width="3" stroke-linejoin="round"/>'
                 '<path d="M39 6v13h13" fill="#BCD2FB" stroke="#7FA5F5" stroke-width="3" stroke-linejoin="round"/>'
                 '<g stroke="#5F8BEF" stroke-width="4" stroke-linecap="round"><line x1="22" y1="32" x2="44" y2="32"/><line x1="22" y1="42" x2="44" y2="42"/><line x1="22" y1="52" x2="34" y2="52"/></g>'),
    "pen": _wrap('<path d="M10 54 14 40 42 12a6 6 0 0 1 9 0l1 1a6 6 0 0 1 0 9L24 50z" fill="#FFD76A" stroke="#F2A93B" stroke-width="3" stroke-linejoin="round"/>'
                 '<path d="M14 40l10 10-14 4z" fill="#FFF2C8" stroke="#F2A93B" stroke-width="3" stroke-linejoin="round"/>'),
    "upload": _wrap('<path d="M18 46a12 12 0 0 1 -2 -23 16 16 0 0 1 31 3 10 10 0 0 1 -1 20z" fill="#BCD2FB" stroke="#5F8BEF" stroke-width="3" stroke-linejoin="round"/>'
                    '<path d="M32 50V28m-8 8 8 -8 8 8" fill="none" stroke="#3B5FC9" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'),
}


def icon_uri(nama: str) -> str:
    return svg_uri(ICONS[nama])


# ikon putih/navy kecil untuk chip banner (satu warna, bisa diwarnai)
def chip_icon_uri(nama: str, warna: str) -> str:
    paths = {
        "cloud": '<path d="M7 18a4.5 4.5 0 0 1 -.6 -8.96A6 6 0 0 1 18 8.5 4 4 0 0 1 17.5 18H13v-5l1.8 1.8 1.4-1.4L12 9.2 7.8 13.4l1.4 1.4L11 13v5z"/>',
        "gear": '<path fill-rule="evenodd" d="M10.3 2h3.4l.5 2.6 1.5.6 2.2-1.5 2.4 2.4-1.5 2.2.6 1.5 2.6.5v3.4l-2.6.5-.6 1.5 1.5 2.2-2.4 2.4-2.2-1.5-1.5.6-.5 2.6h-3.4l-.5-2.6-1.5-.6-2.2 1.5-2.4-2.4 1.5-2.2-.6-1.5L2 13.7v-3.4l2.6-.5.6-1.5-1.5-2.2 2.4-2.4 2.2 1.5 1.5-.6zM12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7z"/>',
        "db": '<path d="M12 3C7.6 3 4 4.3 4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6c0-1.7-3.6-3-8-3zm0 2c3.5 0 5.6.9 6 1-.4.1-2.5 1-6 1s-5.6-.9-6-1c.4-.1 2.5-1 6-1zM6 9.2c1.4.7 3.5 1.1 6 1.1s4.6-.4 6-1.1V12c-.4.1-2.5 1-6 1s-5.6-.9-6-1zm0 5c1.4.7 3.5 1.1 6 1.1s4.6-.4 6-1.1V17c-.4.1-2.5 1-6 1s-5.6-.9-6-1z"/>',
    }
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="{warna}">{paths[nama]}</svg>'
    return svg_uri(svg)


def squiggle_uri() -> str:
    return svg_uri('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 20"><path d="M3 12 q8 -12 16 0 t16 0 t16 0 t16 0" fill="none" stroke="#FFC857" stroke-width="3.5" stroke-linecap="round"/></svg>')
