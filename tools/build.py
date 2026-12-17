"""Builds every SVG in assets/ for the profile README.

Edit the text in INFO, BOOT and BUTTONS below, then run:
    python tools/build.py
Needs Pillow (pip install pillow).
"""
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageEnhance, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONT = "'JetBrains Mono', Consolas, 'SFMono-Regular', Menlo, 'DejaVu Sans Mono', 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", border="#30363d", text="#c9d1d9", key="#ff6fae",
                 value="#e6edf3", dim="#6e7681", gold="#f5c542", ok="#3fb950", art_gain=1.0),
    "light": dict(bg="#ffffff", panel="#f6f8fa", border="#d0d7de", text="#24292f", key="#d6336c",
                  value="#24292f", dim="#6e7781", gold="#a3670b", ok="#1a7f37", art_gain=1.0),
}
# Ruby's palette for the neofetch colour blocks
SWATCHES = ["#2b1a3d", "#8e2a5a", "#d6336c", "#ff6fae", "#ff9e7a", "#f5c542", "#fff1c1", "#ffffff"]

# ---------------------------------------------------------------- neofetch card
INFO = [
    ("OS", "IIT Delhi CSE, B.Tech + M.Tech dual degree"),
    ("Uptime", "2022 -> 2027 (expected)"),
    ("Host", "New Delhi, India"),
    ("Kernel", "linux, with my own gang scheduler patched in"),
    ("Shell", "bash. also wrote one in C++"),
    ("Packages", "50 repos, 1 Chrome + 1 Firefox extension"),
    ("CGPA", "9.05 / 10, department rank 8"),
    ("CPU", "C, C++, Python, C#, OCaml, VHDL"),
    ("GPU", "CUDA, Blelloch scans in shared memory"),
    ("Last.job", "Summer Analyst, GenAI @ Goldman Sachs '26"),
    ("Research", "lattice sieving for SVP (SURA '24)"),
    ("Into", "OS, networks, GPUs, LLM evals"),
    ("Oshi", "Hoshino Ruby ✦"),
    None,
    ("Web", "panda-sarthak.com"),
    ("LinkedIn", "in/panda-sarthak"),
    ("LeetCode", "panda-sarthak"),
    ("X", "@SarthakPanda"),
]

ART_COLS, ART_ROWS = 84, 46
ART_RAMP = " .:-=+*#%@"


def ascii_art():
    """Turns Ruby's face into rows of (char, rgb) cells. Colour carries the picture,
    brightness picks how dense the character is."""
    img = Image.open(ASSETS / "ruby.png").convert("RGB")
    img = img.crop((205, 70, 745, 655))
    img = ImageEnhance.Color(img).enhance(1.25)
    img = ImageEnhance.Contrast(img).enhance(1.15)
    small = img.resize((ART_COLS, ART_ROWS), Image.LANCZOS)
    lum = ImageOps.autocontrast(small.convert("L"), cutoff=1)
    edges = ImageOps.autocontrast(
        img.convert("L").filter(ImageFilter.FIND_EDGES).resize((ART_COLS, ART_ROWS), Image.BOX), cutoff=2)
    rows = []
    for y in range(ART_ROWS):
        row = []
        for x in range(ART_COLS):
            v = lum.getpixel((x, y)) / 255
            v = 0.25 + 0.75 * v  # never fully blank, so the colours always show
            if edges.getpixel((x, y)) > 170:
                v *= 0.45  # outlines read as darker strokes, like the anime linework
            ch = ART_RAMP[min(len(ART_RAMP) - 1, int(v * len(ART_RAMP)))]
            row.append((ch, small.getpixel((x, y))))
        rows.append(row)
    return rows


def hexcol(rgb, gain):
    q = [min(255, int((c // 24) * 24 * gain + 12)) for c in rgb]
    return "#%02x%02x%02x" % tuple(q)


def neofetch(theme):
    t = THEMES[theme]
    w, h = 1040, 540
    out = [svg_open(w, h), style(t, extra="""
.art { font-size: 10.4px; font-weight: 700; }
.info { font-size: 15.5px; }
.cursor { animation: blink 1.06s steps(1) infinite; }
@keyframes blink { 50% { opacity: 0; } }
"""), f'<rect width="{w}" height="{h}" rx="14" fill="{t["panel"]}" stroke="{t["border"]}"/>']

    # left: ascii Ruby, always on a dark "screen" so the colours read in light mode too
    out.append(f'<rect x="12" y="12" width="476" height="{h - 24}" rx="10" fill="#0d1117"/>')
    out.append('<text class="art">')
    lh, x0, y0, aw = 10.6, 24, 34, 452
    for i, row in enumerate(ascii_art()):
        spans, cur, buf = [], None, ""
        for ch, rgb in row:
            col = hexcol(rgb, t["art_gain"])
            if col != cur and buf:
                spans.append(f'<tspan fill="{cur}">{escape(buf)}</tspan>')
                buf = ""
            cur = col
            buf += ch
        spans.append(f'<tspan fill="{cur}">{escape(buf)}</tspan>')
        out.append(f'<tspan x="{x0}" y="{y0 + i * lh:.1f}" textLength="{aw}" lengthAdjust="spacingAndGlyphs">{"".join(spans)}</tspan>')
    out.append("</text>")

    # right: system info
    x, y, lh = 506, 40, 22.5
    out.append(f'<text class="info" x="{x}" y="{y}"><tspan fill="{t["key"]}" font-weight="700">sarthak</tspan>'
               f'<tspan fill="{t["text"]}">@</tspan><tspan fill="{t["gold"]}" font-weight="700">iitd</tspan></text>')
    y += lh
    out.append(f'<text class="info" x="{x}" y="{y}" fill="{t["dim"]}">{"-" * 12}</text>')
    for item in INFO:
        y += lh
        if item is None:
            out.append(f'<text class="info" x="{x}" y="{y}" fill="{t["dim"]}">- contact {"-" * 39}</text>')
            continue
        k, v = item
        out.append(f'<text class="info" x="{x}" y="{y}"><tspan fill="{t["key"]}" font-weight="700">{escape(k)}</tspan>'
                   f'<tspan fill="{t["dim"]}">: </tspan><tspan fill="{t["value"]}">{escape(v)}</tspan></text>')
    y += 18
    for i, c in enumerate(SWATCHES):
        out.append(f'<rect x="{x + i * 34}" y="{y}" width="30" height="16" rx="3" fill="{c}"/>')
    out.append(f'<text class="info" x="{x}" y="{y + 44}"><tspan fill="{t["ok"]}">sarthak@iitd</tspan>'
               f'<tspan fill="{t["text"]}">:</tspan><tspan fill="{t["key"]}">~</tspan><tspan fill="{t["text"]}">$ </tspan>'
               f'<tspan class="cursor" fill="{t["text"]}">█</tspan></text>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- dmesg boot log
# (timestamp, subsystem, message). subsystem "OK" renders as a systemd line.
BOOT = [
    ("0.000000", "boot", "sarthak-os 2022.07 starting on IIT Delhi, CSE dual degree"),
    ("0.004711", "grades", "cgpa 9.05/10, department rank 8, semester merit award (top 7%)"),
    ("0.131072", "olympiad", "KVPY scholar, national top 1% in NSEP and NSEA"),
    ("1.024000", "sura", "research intern with Prof. Rajendra Kumar, shortest vector problem"),
    ("1.048576", "sura", "swapped LSH for RP-tree search in NV-sieve: 2^0.328n -> 2^0.207n"),
    ("2.718281", "kernel", "gang_sched: co-scheduling HPC threads across cores via IPIs"),
    ("2.718302", "kernel", "smart_blk: blk-mq driver with async write cache, tunable in /proc"),
    ("3.141592", "cuda", "blelloch scan online, upsweep + downsweep in shared memory"),
    ("3.300000", "net", "tcp-over-udp up, reno and cubic both behaving on mininet"),
    ("4.200000", "gs-genai", "summer analyst @ Goldman Sachs, Hyderabad"),
    ("4.200420", "gs-genai", "LLM-as-a-judge for attachments + multi-server MCP evals"),
    ("OK", "", "Reached target Graduation (2027). Looking for what comes next."),
]


def bootlog(theme):
    t = THEMES[theme]
    w, lh, top = 1040, 25, 66
    h = top + lh * (len(BOOT) - 1) + 26
    out = [svg_open(w, h), style(t, extra="""
.log { font-size: 14.5px; opacity: 0; animation: show 0.01s forwards; }
@keyframes show { to { opacity: 1; } }
.cursor { animation: blink 1.06s steps(1) infinite; }
@keyframes blink { 50% { opacity: 0; } }
"""), f'<rect width="{w}" height="{h}" rx="14" fill="{t["panel"]}" stroke="{t["border"]}"/>',
           f'<path d="M1 34h{w - 2}" stroke="{t["border"]}"/>']
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        out.append(f'<circle cx="{24 + i * 20}" cy="17.5" r="6" fill="{c}"/>')
    out.append(f'<text x="{w / 2}" y="22" text-anchor="middle" font-size="13" fill="{t["dim"]}">sarthak@iitd: ~ $ dmesg | grep sarthak</text>')
    for i, (ts, sub, msg) in enumerate(BOOT):
        y = top + i * lh
        delay = f"animation-delay:{0.35 + i * 0.32:.2f}s"
        if ts == "OK":
            out.append(f'<text class="log" style="{delay}" x="24" y="{y}"><tspan fill="{t["text"]}">[  </tspan>'
                       f'<tspan fill="{t["ok"]}" font-weight="700">OK</tspan><tspan fill="{t["text"]}">  ] {escape(msg)} </tspan>'
                       f'<tspan class="cursor" fill="{t["key"]}">█</tspan></text>')
        else:
            out.append(f'<text class="log" style="{delay}" x="24" y="{y}" xml:space="preserve"><tspan fill="{t["dim"]}">[{ts:>12}]</tspan> '
                       f'<tspan fill="{t["key"]}">{escape(sub)}:</tspan> <tspan fill="{t["value"]}">{escape(msg)}</tspan></text>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- link buttons
BUTTONS = ["website", "resume", "linkedin", "leetcode", "mail"]
STAR = [  # 7x7 pixel star, like the one in Ruby's eye
    "...#...",
    "...#...",
    "..###..",
    "#######",
    "..###..",
    ".##.##.",
    "#.....#",
]


def button(label, theme):
    t = THEMES[theme]
    w, h = 200, 52
    out = [svg_open(w, h), style(t, extra="""
.star { animation: twinkle 2.4s ease-in-out infinite; transform-origin: 30px 26px; }
@keyframes twinkle { 50% { opacity: 0.45; transform: scale(0.85) rotate(12deg); } }
"""), f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="10" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
           f'<rect x="12" y="{h - 4}" width="{w - 24}" height="3" rx="1.5" fill="{t["key"]}"/>', '<g class="star">']
    for r, line in enumerate(STAR):
        for c, ch in enumerate(line):
            if ch == "#":
                out.append(f'<rect x="{19.5 + c * 3}" y="{15.5 + r * 3}" width="3" height="3" fill="{t["gold"]}"/>')
    out.append("</g>")
    out.append(f'<text x="50" y="32" font-size="17" fill="{t["value"]}"><tspan fill="{t["dim"]}">~/</tspan>{escape(label)}</text>')
    out.append(f'<text x="{w - 18}" y="32" font-size="16" text-anchor="end" fill="{t["key"]}">↗</text>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- helpers
def svg_open(w, h):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="{FONT}">')


def style(t, extra=""):
    return f"<style>\ntext, tspan {{ white-space: pre; }}\n{extra}</style>"


def main():
    ASSETS.mkdir(exist_ok=True)
    for theme in THEMES:
        (ASSETS / f"neofetch-{theme}.svg").write_text(neofetch(theme), encoding="utf-8")
        (ASSETS / f"dmesg-{theme}.svg").write_text(bootlog(theme), encoding="utf-8")
        for b in BUTTONS:
            (ASSETS / f"btn-{b}-{theme}.svg").write_text(button(b, theme), encoding="utf-8")
    print("built", len(list(ASSETS.glob("*.svg"))), "svgs")


if __name__ == "__main__":
    main()
