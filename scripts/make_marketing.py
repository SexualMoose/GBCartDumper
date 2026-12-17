#!/usr/bin/env python3
"""Regenerates every image in marketing/assets/ from this file alone.

Run from the repo root:  python3 scripts/make_marketing.py
Needs: Pillow, and rsvg-convert (librsvg) on the PATH. Fonts come from macOS
(Helvetica Neue for text, Menlo for the log lines). The kit mark is drawn here
as SVG; nothing is copied from the app's resources. Never edit the output by
hand: change this file and run it again.
"""
import io
import subprocess
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "marketing" / "assets"

INK = "#0B0E13"
SLATE = "#161B22"
TEAL = "#2FD3B5"
AMBER = "#F2B544"
PAPER = "#F4F6F8"
TEXT_ON_DARK = "#E6EAF2"
MUTED_ON_DARK = "#9AA4B2"

HN = "/System/Library/Fonts/HelveticaNeue.ttc"
MENLO = "/System/Library/Fonts/Menlo.ttc"
WEIGHT = {"r": 0, "b": 1, "m": 10}


@lru_cache(maxsize=None)
def font(size, weight="r"):
    return ImageFont.truetype(HN, int(round(size)), index=WEIGHT[weight])


@lru_cache(maxsize=None)
def mono(size):
    return ImageFont.truetype(MENLO, int(round(size)), index=0)


def hex_rgb(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


# ---------------------------------------------------------------- kit mark
# A plain cartridge: light body, dark label with a few data bits, ridges and
# a row of contacts. Drawn on a 1024 grid. radius 0 gives the full-bleed
# square; the rounded versions only differ in the corner clip.

ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="{px}" height="{px}" viewBox="0 0 1024 1024">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22334A"/><stop offset="1" stop-color="#0B0E13"/></linearGradient>
<radialGradient id="glow" cx="512" cy="470" r="430" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#2FD3B5" stop-opacity="0.30"/><stop offset="1" stop-color="#2FD3B5" stop-opacity="0"/></radialGradient>
<linearGradient id="body" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D8E0EA"/><stop offset="1" stop-color="#A7B5C6"/></linearGradient>
<filter id="blur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="20"/></filter>
<clipPath id="clip"><rect width="1024" height="1024" rx="{r}"/></clipPath>
</defs>
<g clip-path="url(#clip)">
<rect width="1024" height="1024" fill="url(#bg)"/>
<rect width="1024" height="1024" fill="url(#glow)"/>
<rect x="3" y="3" width="1018" height="1018" rx="{r}" fill="none" stroke="#FFFFFF" stroke-opacity="{edge}" stroke-width="6"/>
<g transform="translate(512 512) scale(1.14) translate(-512 -510)">
<rect x="312" y="262" width="400" height="560" rx="50" fill="#000000" opacity="0.45" filter="url(#blur)"/>
<rect x="352" y="700" width="320" height="100" rx="14" fill="#1B2633"/>
{strips}
<rect x="292" y="220" width="440" height="500" rx="46" fill="url(#body)"/>
<rect x="292" y="220" width="440" height="500" rx="46" fill="none" stroke="#FFFFFF" stroke-opacity="0.35" stroke-width="4"/>
<rect x="332" y="290" width="360" height="270" rx="22" fill="#0F1620"/>
<rect x="364" y="322" width="190" height="24" rx="12" fill="#2FD3B5"/>
{bits}
{ridges}
</g>
</g>
</svg>
"""


def _strips():
    return "".join(
        f'<rect x="{372 + i * 36}" y="722" width="22" height="66" rx="5" fill="#F2B544"/>'
        for i in range(8)
    )


def _bits():
    pattern = ["1011", "0110"]
    out = []
    for row, bits in enumerate(pattern):
        y = 392 + row * 76
        for col, b in enumerate(bits):
            x = 370 + col * 76
            if b == "1":
                out.append(f'<rect x="{x}" y="{y}" width="56" height="56" rx="10" fill="#2FD3B5"/>')
            else:
                out.append(
                    f'<rect x="{x + 3}" y="{y + 3}" width="50" height="50" rx="8" '
                    f'fill="none" stroke="#2FD3B5" stroke-width="6"/>'
                )
    return "".join(out)


def _ridges():
    return "".join(
        f'<line x1="382" y1="{y}" x2="642" y2="{y}" stroke="#8494A8" stroke-width="12" stroke-linecap="round"/>'
        for y in (606, 632, 658)
    )


def icon(px, radius_frac):
    """Render the mark at px square. radius_frac 0 = full-bleed square."""
    svg = ICON_SVG.format(
        px=px, r=int(1024 * radius_frac), edge=0.18 if radius_frac else 0,
        strips=_strips(), bits=_bits(), ridges=_ridges()
    )
    png = subprocess.run(
        ["rsvg-convert", "-w", str(px), "-h", str(px)],
        input=svg.encode(), capture_output=True, check=True,
    ).stdout
    return Image.open(io.BytesIO(png)).convert("RGBA")


# ------------------------------------------------------------ phone screens
# Screens are drawn from the app's own layout (card order, labels, spacing)
# at 1080x2400 px, which is 450 x 1000 dp at 2.4 px per dp. Every title and
# serial number below is made up.

DENSITY = 2.4
SS = 2                      # supersampling
K = DENSITY * SS            # canvas pixels per dp
W_PX, H_PX = 1080, 2400
W_DP, H_DP = W_PX / DENSITY, H_PX / DENSITY

BG = "#000000"
SURFACE = "#0B0E13"
SURFACE_VAR = "#161B22"
ON_SURFACE = "#E6EAF2"
ON_VAR = "#9AA4B2"
ERROR = "#FF6B6B"
OUTLINE = "#2A313C"
ACCENT = "#54D1D1"          # one fixed hue (the app picks a random hue)
ACCENT_CONT = "#3D6666"
TONAL = "#4A4458"
ON_TONAL = "#E8DEF8"
CHIP_LINE = "#49454F"


def blend(fg, bg, a):
    f, b = hex_rgb(fg), hex_rgb(bg)
    return tuple(int(round(f[i] * a + b[i] * (1 - a))) for i in range(3))


class Screen:
    def __init__(self):
        self.im = Image.new("RGB", (int(W_PX * SS), int(H_PX * SS)), BG)
        self.d = ImageDraw.Draw(self.im, "RGBA")
        self.scroll = 0.0

    # geometry in dp; content calls go through the scroll offset
    def _b(self, x, y, w, h):
        y = y - self.scroll
        return [x * K, y * K, (x + w) * K - 1, (y + h) * K - 1]

    def rr(self, x, y, w, h, r, fill=None, line=None, lw=1):
        self.d.rounded_rectangle(self._b(x, y, w, h), radius=r * K, fill=fill,
                                 outline=line, width=max(1, int(lw * K)) if line else 0)

    def circle(self, cx, cy, r, fill=None, line=None, lw=1):
        cy -= self.scroll
        self.d.ellipse([(cx - r) * K, (cy - r) * K, (cx + r) * K, (cy + r) * K],
                       fill=fill, outline=line, width=max(1, int(lw * K)) if line else 0)

    def line(self, pts, color, lw=2, joint="curve"):
        p = [(x * K, (y - self.scroll) * K) for x, y in pts]
        self.d.line(p, fill=color, width=max(1, int(lw * K)), joint=joint)

    def poly(self, pts, color):
        self.d.polygon([(x * K, (y - self.scroll) * K) for x, y in pts], fill=color)

    def tw(self, s, size, weight="r", fam="hn"):
        f = mono(size * K) if fam == "mono" else font(size * K, weight)
        return f.getlength(s) / K

    def text(self, x, cy, s, size, color, weight="r", fam="hn", anchor="l"):
        f = mono(size * K) if fam == "mono" else font(size * K, weight)
        self.d.text((x * K, (cy - self.scroll) * K), s, font=f, fill=color, anchor=anchor + "m")

    def wrap(self, s, size, maxw, weight="r", fam="hn"):
        lines, cur = [], ""
        for word in s.split(" "):
            trial = word if not cur else cur + " " + word
            if self.tw(trial, size, weight, fam) <= maxw or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
        return lines


# icons on a 24 dp grid; (x, y) is the top-left corner, simple strokes only
def _m(x, y, pts, s=1.0):
    return [(x + px * s, y + py * s) for px, py in pts]


def ic_usb(sc, x, y, c):
    sc.line(_m(x, y, [(12, 4), (12, 20)]), c, 1.8)
    sc.poly(_m(x, y, [(12, 1.5), (9.2, 5.5), (14.8, 5.5)]), c)
    sc.circle(x + 12, y + 20.2, 2.4, fill=c)
    sc.line(_m(x, y, [(12, 15), (7, 11), (7, 9.5)]), c, 1.6)
    sc.rr(x + 5.4, y + 7, 3.2, 3.2, 0.5, fill=c)
    sc.line(_m(x, y, [(12, 12), (17, 8.5), (17, 7.5)]), c, 1.6)
    sc.circle(x + 17, y + 6.4, 1.7, fill=c)


def ic_wand(sc, x, y, c):
    sc.line(_m(x, y, [(4, 20), (14, 10)]), c, 2.4)
    sc.poly(_m(x, y, [(17, 3), (18.2, 6), (21, 7.2), (18.2, 8.4), (17, 11.4), (15.8, 8.4), (13, 7.2), (15.8, 6)]), c)
    sc.poly(_m(x, y, [(7, 4), (7.6, 5.4), (9, 6), (7.6, 6.6), (7, 8), (6.4, 6.6), (5, 6), (6.4, 5.4)]), c)


def ic_check_circle(sc, x, y, c, mark=BG):
    sc.circle(x + 12, y + 12, 9.5, fill=c)
    sc.line(_m(x, y, [(7.6, 12.4), (10.6, 15.4), (16.6, 9)]), mark, 2.2)


def ic_chip(sc, x, y, c):
    sc.rr(x + 6, y + 6, 12, 12, 1.5, fill=c)
    sc.rr(x + 9, y + 9, 6, 6, 0.8, fill=SURFACE)
    for t in (9.5, 14):
        sc.line(_m(x, y, [(t, 3), (t, 6)]), c, 1.5)
        sc.line(_m(x, y, [(t, 18), (t, 21)]), c, 1.5)
        sc.line(_m(x, y, [(3, t), (6, t)]), c, 1.5)
        sc.line(_m(x, y, [(18, t), (21, t)]), c, 1.5)


def ic_folder_open(sc, x, y, c):
    sc.poly(_m(x, y, [(3, 6), (9.5, 6), (11.5, 8.2), (20, 8.2), (20, 10), (6.5, 10), (3, 17)]), c)
    sc.poly(_m(x, y, [(7.2, 11.2), (22, 11.2), (18.4, 19), (3.6, 19)]), c)


def ic_search(sc, x, y, c):
    sc.circle(x + 10, y + 10, 5.6, line=c, lw=2)
    sc.line(_m(x, y, [(14.2, 14.2), (20, 20)]), c, 2.2)


def ic_play(sc, x, y, c):
    sc.poly(_m(x, y, [(8, 5), (8, 19), (19, 12)]), c)


def ic_close(sc, x, y, c):
    sc.line(_m(x, y, [(6, 6), (18, 18)]), c, 2)
    sc.line(_m(x, y, [(18, 6), (6, 18)]), c, 2)


def ic_copy(sc, x, y, c):
    sc.rr(x + 8, y + 7, 10, 12, 1.6, line=c, lw=1.8)
    sc.line(_m(x, y, [(15, 4.5), (8, 4.5), (6, 6), (6, 15)]), c, 1.8)


def ic_sweep(sc, x, y, c):
    sc.line(_m(x, y, [(4, 8), (13, 8)]), c, 1.8)
    sc.line(_m(x, y, [(4, 12), (13, 12)]), c, 1.8)
    sc.line(_m(x, y, [(4, 16), (9, 16)]), c, 1.8)
    sc.line(_m(x, y, [(14, 14), (15, 20), (21, 20), (22, 14), (14, 14)]), c, 1.6)
    sc.line(_m(x, y, [(13.4, 12.6), (22.6, 12.6)]), c, 1.8)


def ic_dropdown(sc, x, y, c):
    sc.poly(_m(x, y, [(7, 10), (17, 10), (12, 15)]), c)


# components; each draws at y (dp) and returns its height in dp
PAD = 20
CARD_W = W_DP - 2 * PAD
GAP = 14


def card(sc, y, h, fill=SURFACE):
    sc.rr(PAD, y, CARD_W, h, 18, fill=fill)


def button_w(sc, label, icon=True):
    return sc.tw(label, 14, "m") + 48 + (32 if icon else 0)


def button(sc, x, y, w, label, kind, enabled=True, icon=None, h=40):
    if enabled:
        bg, fg = (ACCENT, "#000000") if kind == "filled" else (TONAL, ON_TONAL)
    else:
        bg, fg = blend(ON_SURFACE, BG, 0.12), blend(ON_SURFACE, BG, 0.38)
    sc.rr(x, y, w, h, h / 2, fill=bg)
    cy = y + h / 2
    if label is None:
        icon(sc, x + (w - 24) / 2, cy - 12, fg)
        return
    tw = sc.tw(label, 14, "m")
    total = tw + (32 if icon else 0)
    left = x + (w - total) / 2
    if icon:
        icon(sc, left, cy - 12, fg)
        left += 32
    sc.text(left, cy, label, 14, fg, "m")


def device_card(sc, y, connected, label, status=None):
    bw = button_w(sc, "Rescan", icon=False)
    col_x = PAD + 18 + 10 + 12 + 24 + 12
    col_w = PAD + CARD_W - 18 - bw - col_x
    lines = sc.wrap(label, 14, col_w)
    col_h = 22 + 20 * len(lines)
    row_h = max(40, col_h)
    h = 36 + row_h + (34 if status else 0)
    card(sc, y, h)
    top = y + 18
    mid = top + row_h / 2
    sc.circle(PAD + 18 + 5, mid, 5, fill=ACCENT if connected else "#555B66")
    ic_usb(sc, PAD + 18 + 10 + 12, mid - 12, ON_VAR)
    sc.text(col_x, mid - col_h / 2 + 11, "Flasher attached" if connected else "No flasher", 17, ON_SURFACE, "m")
    for i, ln in enumerate(lines):
        sc.text(col_x, mid - col_h / 2 + 22 + 10 + 20 * i, ln, 14, ON_VAR)
    button(sc, PAD + CARD_W - 18 - bw, mid - 20, bw, "Rescan", "tonal")
    if status:
        sy = top + row_h + 10 + 12
        kind, msg = status
        if kind == "ok":
            ic_check_circle(sc, PAD + 18, sy - 12, ACCENT)
            sc.text(PAD + 18 + 32, sy, msg, 14, ACCENT)
    return h


def field(sc, x, y, w, label, value, card_fill=SURFACE):
    sc.rr(x, y, w, 56, 4, line=OUTLINE, lw=1)
    lw_ = sc.tw(label, 12) + 8
    sc.rr(x + 12, y - 4, lw_, 8, 0, fill=card_fill)
    sc.text(x + 16, y, label, 12, ON_VAR)
    sc.text(x + 16, y + 28, value, 16, ON_SURFACE)
    ic_dropdown(sc, x + w - 12 - 24, y + 16, ON_VAR)


def settings_card(sc, y, baud, mbc_label, folder):
    h = 252
    card(sc, y, h)
    x, w = PAD + 18, CARD_W - 36
    sc.text(x, y + 18 + 11, "Settings", 17, ON_SURFACE, "m")
    field(sc, x, y + 18 + 22 + 14, w, "Baud rate", f"{baud} baud")
    field(sc, x, y + 18 + 22 + 14 + 56 + 14, w, "MBC (memory controller)", mbc_label)
    ry = y + 18 + 22 + 14 + 56 + 14 + 56 + 14
    ic_folder_open(sc, x, ry + 8, ON_VAR)
    sc.text(x + 36, ry + 10, "Save folder", 14, ON_VAR)
    sc.text(x + 36, ry + 30, folder, 14, ON_SURFACE)
    bw = button_w(sc, "Choose", icon=False)
    button(sc, x + w - bw, ry, bw, "Choose", "tonal")
    return h


def cart_card(sc, y, title, ext, mbc, kib, type_hex, header_ok=True):
    h = 128
    card(sc, y, h)
    x = PAD + 18
    ic_chip(sc, x, y + 18 + 2, ACCENT)
    sc.text(x + 34, y + 18 + 14, title, 22, ON_SURFACE, "b")
    cx = x
    for i, t in enumerate([f".{ext}", mbc, f"{kib} KiB"]):
        w = sc.tw(t, 14, "m") + 32
        sc.rr(cx, y + 52, w, 32, 8, line=CHIP_LINE, lw=1)
        sc.text(cx + 16, y + 68, t, 14, ACCENT if i == 0 else ON_SURFACE, "m")
        cx += w + 6
    sc.text(x, y + 100, f"Type {type_hex} · header {'OK' if header_ok else 'BAD'}", 14, ON_VAR)
    return h


def progress_card(sc, y, label, done_kib, total_kib):
    h = 106
    card(sc, y, h)
    x, w = PAD + 18, CARD_W - 36
    frac = done_kib / total_kib
    sc.text(x, y + 18 + 11, label, 17, ON_SURFACE, "m")
    by = y + 18 + 22 + 10
    sc.rr(x, by, w, 8, 4, fill=TONAL)
    sc.rr(x, by, max(8, w * frac), 8, 4, fill=ACCENT)
    sc.text(x, by + 8 + 10 + 10, f"{done_kib} / {total_kib} KiB  ({int(frac * 100)} %)", 14, ON_VAR)
    return h


def action_row(sc, y, busy, can_scan, can_dump):
    if busy:
        bw = (CARD_W - 24 - 72) / 2
    else:
        bw = (CARD_W - 12) / 2
    button(sc, PAD, y, bw, "Scan cart", "tonal", enabled=(not busy and can_scan), icon=ic_search)
    button(sc, PAD + bw + 12, y, bw, "Dump ROM", "filled", enabled=(not busy and can_dump), icon=ic_play)
    if busy:
        button(sc, PAD + 2 * bw + 24, y, 72, None, "tonal", icon=ic_close)
    return 40


def last_dump_card(sc, y, name):
    h = 74
    card(sc, y, h, fill=ACCENT_CONT)
    sc.text(PAD + 16, y + 16 + 11, "Last dump saved", 17, "#FFFFFF", "m")
    sc.text(PAD + 16, y + 16 + 22 + 10, name, 14, "#FFFFFF")
    return h


def log_card(sc, y, lines):
    inner_w = CARD_W - 28
    rows = []
    for ln in lines:
        rows += sc.wrap(ln, 14, inner_w, fam="mono") if sc.tw(ln, 14, fam="mono") > inner_w else [ln]
    logh = min(260, max(80, 20 * len(rows)))
    h = 14 + 48 + 6 + logh + 14
    card(sc, y, h, fill=SURFACE_VAR)
    x = PAD + 14
    sc.text(x + 4, y + 14 + 24, "Log", 17, ON_SURFACE, "m")
    tint = ON_SURFACE if lines else ON_VAR
    right = PAD + CARD_W - 14
    ic_sweep(sc, right - 48 + 12, y + 14 + 12, tint)
    ic_copy(sc, right - 96 + 12, y + 14 + 12, tint)
    ty = y + 14 + 48 + 6
    if not lines:
        sc.text(x, ty + 10, "—", 14, ON_VAR)
    for i, r in enumerate(rows):
        if 20 * (i + 1) > logh:
            break
        sc.text(x, ty + 10 + 20 * i, r, 14, ON_SURFACE, fam="mono")
    return h


def system_bars(sc):
    """Status bar and top app bar, drawn last so scrolled content slides under them."""
    sc.scroll = 0
    sc.rr(0, 0, W_DP, 96, 0, fill=BG)
    sc.text(24, 16, "10:15", 14, "#FFFFFF", "m")
    bx = W_DP - 24 - 22
    sc.rr(bx, 11, 22, 11, 3, line="#FFFFFF", lw=1.2)
    sc.rr(bx + 2, 13, 14, 7, 1.5, fill="#FFFFFF")
    for i in range(4):
        hh = 4 + i * 2
        sc.rr(bx - 34 + i * 6, 22 - hh, 4, hh, 1, fill="#FFFFFF")
    sc.text(W_DP / 2, 32 + 32, "GB Cart Dumper", 22, ON_SURFACE, "b", anchor="m")
    sc.rr(W_DP / 2 - 56, H_DP - 14, 112, 4, 2, fill=blend("#FFFFFF", BG, 0.7))


def stamp(t):
    return f"[{t}] "


def screen_idle():
    sc = Screen()
    y = 108
    y += device_card(sc, y, True, "FT232R 0403:6001 · A1B2C3D4") + GAP
    button(sc, PAD, y, CARD_W, "Auto-detect baud + MBC", "filled", icon=ic_wand)
    y += 40 + GAP
    y += settings_card(sc, y, 375000, "ROM only (no MBC)", "No folder chosen") + 3 * GAP
    y += action_row(sc, y, False, True, False) + GAP
    log_card(sc, y, [])
    system_bars(sc)
    return sc


def screen_autodetect():
    sc = Screen()
    y = 108
    status = ("ok", "Detected · 375000 baud · ROM only (no MBC)")
    y += device_card(sc, y, True, "FT232R 0403:6001 · A1B2C3D4", status) + GAP
    button(sc, PAD, y, CARD_W, "Re-run auto-detect", "filled", icon=ic_wand)
    y += 40 + GAP
    y += settings_card(sc, y, 375000, "ROM only (no MBC)", "Documents/GB backups") + 3 * GAP
    y += action_row(sc, y, False, True, False) + GAP
    log = [
        stamp("10:14:52") + "— 375000 baud —",
        stamp("10:14:52") + "  · ROM only (no MBC) ...",
        stamp("10:14:53") + "  ✓ 375000 · ROM only (no MBC) — logo verified",
        stamp("10:14:53") + "Auto-detect success: 375000 baud · ROM only (no MBC)",
    ]
    log_card(sc, y, log)
    system_bars(sc)
    return sc


SAMPLE = dict(title="SAMPLE CART", ext="gb", mbc="ROM only (no MBC)", kib=32, type_hex="0x00")
FOLDER = "Documents/GB backups"
FLASHER = "FT232R 0403:6001 · A1B2C3D4"
REMEMBERED = stamp("10:15:58") + "Recognised flasher A1B2C3D4 — reusing saved baud=375000, MBC=ROM only (no MBC)."
READING = stamp("10:16:04") + "Reading bank 0 @ 375000 baud · ROM only (no MBC) ..."
HEADER = stamp("10:16:05") + "Header: SAMPLE CART · ROM only (no MBC) · 32 KiB · checksum OK · logo OK"
DUMPING = stamp("10:16:20") + "Dumping 2 banks (32 KiB) @ 375000 baud using ROM only (no MBC)..."
CHECKSUM = stamp("10:16:21") + "Global checksum OK (0x6B2F)."
SAVED_NAME = "SAMPLE CART-20261217-101621.gb"
SAVED = stamp("10:16:21") + f"Saved → {SAVED_NAME} (32768 bytes)"


def _top(sc, busy=False):
    y = 108
    y += device_card(sc, y, True, FLASHER) + GAP
    button(sc, PAD, y, CARD_W, "Auto-detect baud + MBC", "filled", enabled=not busy, icon=ic_wand)
    y += 40 + GAP
    y += settings_card(sc, y, 375000, "ROM only (no MBC)", FOLDER) + GAP
    y += cart_card(sc, y, **SAMPLE) + GAP
    return y


def screen_scan():
    sc = Screen()
    y = _top(sc) + GAP          # the hidden progress slot still adds a gap
    y += action_row(sc, y, False, True, True) + GAP
    log_card(sc, y, [REMEMBERED, READING, HEADER])
    system_bars(sc)
    return sc


def screen_dumping():
    sc = Screen()
    sc.scroll = 148
    y = _top(sc, busy=True)
    y += progress_card(sc, y, "Dumping ROM", 16, 32) + GAP
    y += action_row(sc, y, True, True, True) + GAP
    log_card(sc, y, [REMEMBERED, READING, HEADER, DUMPING])
    system_bars(sc)
    return sc


def screen_saved():
    sc = Screen()
    sc.scroll = 148
    y = _top(sc) + GAP
    y += action_row(sc, y, False, True, True) + GAP
    y += last_dump_card(sc, y, SAVED_NAME) + GAP
    log_card(sc, y, [REMEMBERED, READING, HEADER, DUMPING, CHECKSUM, SAVED])
    system_bars(sc)
    return sc


SCREENS = [
    ("phone-1-flasher-attached", screen_idle),
    ("phone-2-auto-detect", screen_autodetect),
    ("phone-3-scan-result", screen_scan),
    ("phone-4-dumping", screen_dumping),
    ("phone-5-saved", screen_saved),
]


def render_screen(fn):
    sc = fn()
    return sc.im.resize((W_PX, H_PX), Image.LANCZOS)


# ------------------------------------------------- wordmark, phone, social
ROUND = 0.22


def rounded(px):
    return icon(px, ROUND)


def wordmark(fg):
    img = Image.new("RGBA", (1360, 360), (0, 0, 0, 0))
    img.alpha_composite(rounded(240), (60, 60))
    size = 150
    while font(size, "b").getlength("GB Cart Dumper") > 1360 - 340 - 60:
        size -= 2
    ImageDraw.Draw(img).text((340, 180), "GB Cart Dumper", font=font(size, "b"), fill=fg, anchor="lm")
    return img


def phone(shot, height):
    """A plain dark handset around a screen image, returned as RGBA."""
    s = 2
    h = height * s
    sh = int(h * 0.965)
    sw = int(sh * shot.width / shot.height)
    bez = int((h - sh) / 2)
    w = sw + 2 * bez
    body = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(body)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=int(w * 0.13), fill="#1E242D")
    d.rounded_rectangle([2, 2, w - 3, h - 3], radius=int(w * 0.13) - 2, outline="#3A4452", width=2)
    scr = shot.resize((sw, sh), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (sw, sh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, sw - 1, sh - 1], radius=int(w * 0.10), fill=255)
    body.paste(scr, (bez, bez), mask)
    d.ellipse([w / 2 - 9 * s, bez + 14 * s, w / 2 + 9 * s, bez + 14 * s + 18 * s], fill="#05070A")
    return body.resize((w // s, h // s), Image.LANCZOS)


def social_card(shot):
    w, h = 1200, 630
    img = Image.new("RGBA", (w, h), hex_rgb(INK))
    d = ImageDraw.Draw(img)
    for yy in range(h):                       # soft vertical lift at the top
        t = 1 - yy / h
        d.line([(0, yy), (w, yy)], fill=blend("#22334A", INK, 0.55 * t * t))
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([700, 60, 1180, 600], fill=hex_rgb(TEAL, 46))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(90)))
    img.alpha_composite(rounded(120), (84, 150))
    d = ImageDraw.Draw(img)
    d.text((84, 330), "GB Cart Dumper", font=font(74, "b"), fill=TEXT_ON_DARK, anchor="ls")
    d.text((86, 392), "Back up cartridges from your phone.", font=font(34), fill=TEAL, anchor="ls")
    for i, on in enumerate("10110100"):        # a row of data bits
        x = 86 + i * 44
        if on == "1":
            d.rounded_rectangle([x, 450, x + 28, 478], radius=6, fill=TEAL)
        else:
            d.rounded_rectangle([x, 450, x + 28, 478], radius=6, outline=TEAL, width=3)
    ph = phone(shot, 790)
    img.alpha_composite(ph, (w - 84 - ph.width, 68))
    return img.convert("RGB")


def jpeg_bytes(im, limit):
    for q in range(92, 40, -4):
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
        if buf.tell() <= limit:
            return buf.getvalue()
    return buf.getvalue()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    sizes = {}

    def save(name, im):
        path = OUT / name
        im.save(path, optimize=True)
        sizes[name] = path.stat().st_size

    save("logo-1024.png", rounded(1024))
    save("logo-1024-square.png", icon(1024, 0).convert("RGB"))
    for px in (512, 256, 180):
        save(f"logo-{px}.png", rounded(px))
    save("wordmark-on-light.png", wordmark(hex_rgb(INK)))
    save("wordmark-on-dark.png", wordmark(hex_rgb(PAPER)))

    shots = {}
    for name, fn in SCREENS:
        shot = render_screen(fn)
        shots[name] = shot
        save(f"{name}.png", shot)
        web = shot.resize((720, 1600), Image.LANCZOS)
        data = jpeg_bytes(web, 300_000)
        wname = "web-" + name.replace("phone-", "gbcartdumper-") + ".jpg"
        (OUT / wname).write_bytes(data)
        sizes[wname] = len(data)

    save("social-card.png", social_card(shots["phone-3-scan-result"]))
    for k, v in sorted(sizes.items()):
        print(f"{k:42s}{v / 1024:9.1f} KiB")


if __name__ == "__main__":
    main()
