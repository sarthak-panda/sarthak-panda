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
SWATCHES = ["#2b1a3d", "#8e2a5a", "#d6336c", "#ff6fae", "#ff9e7a", "#f5c542", "#1793d1", "#ffffff"]
ARCH_BLUE = "#1793d1"
# Arch Linux mark from Simple Icons (CC0), viewBox 0 0 24 24
ARCH_PATH = ("M11.39.605C10.376 3.092 9.764 4.72 8.635 7.132c.693.734 1.543 1.589 2.923 2.554-1.484-.61-2.496-1.224-3.252-1.86"
             "C6.86 10.842 4.596 15.138 0 23.395c3.612-2.085 6.412-3.37 9.021-3.862a6.61 6.61 0 01-.171-1.547l.003-.115"
             "c.058-2.315 1.261-4.095 2.687-3.973 1.426.12 2.534 2.096 2.478 4.409a6.52 6.52 0 01-.146 1.243"
             "c2.58.505 5.352 1.787 8.914 3.844-.702-1.293-1.33-2.459-1.929-3.57-.943-.73-1.926-1.682-3.933-2.713"
             "1.38.359 2.367.772 3.137 1.234-6.09-11.334-6.582-12.84-8.67-17.74z")

# ---------------------------------------------------------------- neofetch card
INFO = [
    ("OS", "Arch Linux x86_64, btw"),
    ("Host", "IIT Delhi, CSE B.Tech + M.Tech dual degree"),
    ("Uptime", "2022 -> 2027 (expected), New Delhi"),
    ("Kernel", "linux-arch + a gang scheduler I wrote"),
    ("Shell", "bash. also wrote one in C++"),
    ("Packages", "50 (git), 2 (browser addons)"),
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
        if k == "OS":
            out.append(f'<path transform="translate({x + 40},{y - 13.5}) scale(0.66)" d="{ARCH_PATH}" fill="{ARCH_BLUE}"/>')
            out.append(f'<text class="info" x="{x}" y="{y}"><tspan fill="{t["key"]}" font-weight="700">OS</tspan>'
                       f'<tspan fill="{t["dim"]}">: </tspan><tspan dx="22" fill="{ARCH_BLUE}" font-weight="700">Arch Linux</tspan>'
                       f'<tspan fill="{t["value"]}"> x86_64, btw</tspan></text>')
            continue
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
    ("0.000000", "boot", "Linux version 6.x-arch1 (sarthak@iitd), IIT Delhi CSE dual degree, 2022.07"),
    ("WELCOME", "", ""),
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
        if ts == "WELCOME":
            out.append(f'<text class="log" style="{delay}" x="24" y="{y}"><tspan fill="{t["text"]}">Welcome to </tspan>'
                       f'<tspan fill="{ARCH_BLUE}" font-weight="700">Arch Linux</tspan><tspan fill="{t["text"]}">!</tspan></text>')
        elif ts == "OK":
            out.append(f'<text class="log" style="{delay}" x="24" y="{y}"><tspan fill="{t["text"]}">[  </tspan>'
                       f'<tspan fill="{t["ok"]}" font-weight="700">OK</tspan><tspan fill="{t["text"]}">  ] {escape(msg)} </tspan>'
                       f'<tspan class="cursor" fill="{t["key"]}">█</tspan></text>')
        else:
            out.append(f'<text class="log" style="{delay}" x="24" y="{y}" xml:space="preserve"><tspan fill="{t["dim"]}">[{ts:>12}]</tspan> '
                       f'<tspan fill="{t["key"]}">{escape(sub)}:</tspan> <tspan fill="{t["value"]}">{escape(msg)}</tspan></text>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- pacman install
PKGS = ["floating-media-controller", "low-battery-red-screen", "flowsim"]


def pacman(theme):
    t = THEMES[theme]
    w, lh, top = 1040, 24, 66
    step = 0.28
    lines = []  # (kind, payload)
    lines.append(("cmd", "sudo pacman -S " + " ".join(PKGS)))
    lines.append(("plain", "resolving dependencies..."))
    lines.append(("plain", "looking for conflicting packages..."))
    lines.append(("gap", ""))
    lines.append(("pkgs", ""))
    lines.append(("gap", ""))
    lines.append(("size", ""))
    lines.append(("gap", ""))
    lines.append(("ask", ""))
    for i, name in enumerate(PKGS):
        lines.append(("bar", (i, name)))
    lines.append(("hook", ":: Running post-transaction hooks..."))
    lines.append(("plain", "(1/1) Arming the red screen for when you hit 19%..."))
    h = top + lh * (len(lines) - 1) + 26
    out = [svg_open(w, h), style(t, extra="""
.l { font-size: 14.5px; opacity: 0; animation: show 0.01s forwards; }
@keyframes show { to { opacity: 1; } }
"""), f'<rect width="{w}" height="{h}" rx="14" fill="{t["panel"]}" stroke="{t["border"]}"/>',
           f'<path d="M1 34h{w - 2}" stroke="{t["border"]}"/>']
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        out.append(f'<circle cx="{24 + i * 20}" cy="17.5" r="6" fill="{c}"/>')
    out.append(f'<path transform="translate({w / 2 - 118},8.5) scale(0.6)" d="{ARCH_PATH}" fill="{ARCH_BLUE}"/>')
    out.append(f'<text x="{w / 2 + 8}" y="22" text-anchor="middle" font-size="13" fill="{t["dim"]}">sarthak@iitd: ~ $ pacman</text>')

    t_now = 0.3
    bar_x, bar_w, bar_cells = 470, 330, 34
    for n, (kind, val) in enumerate(lines):
        y = top + n * lh
        d = f"animation-delay:{t_now:.2f}s"
        a = f'class="l" style="{d}" x="24" y="{y}"'
        if kind == "cmd":
            out.append(f'<text {a}><tspan fill="{t["ok"]}">$ </tspan><tspan fill="{t["value"]}">{escape(val)}</tspan></text>')
        elif kind == "plain":
            out.append(f'<text {a} fill="{t["text"]}">{escape(val)}</text>')
        elif kind == "pkgs":
            names = "  ".join(f"{p}-1.0" for p in PKGS)
            out.append(f'<text {a}><tspan fill="{t["text"]}" font-weight="700">Packages ({len(PKGS)})  </tspan>'
                       f'<tspan fill="{t["value"]}">{escape(names)}</tspan></text>')
        elif kind == "size":
            out.append(f'<text {a}><tspan fill="{t["text"]}" font-weight="700">Total Installed Size:  </tspan>'
                       f'<tspan fill="{t["value"]}">tiny. one of them is 34 KB.</tspan></text>')
        elif kind == "ask":
            out.append(f'<text {a}><tspan fill="{ARCH_BLUE}" font-weight="700">:: </tspan>'
                       f'<tspan fill="{t["text"]}" font-weight="700">Proceed with installation? [Y/n] </tspan>'
                       f'<tspan fill="{t["value"]}">y</tspan></text>')
        elif kind == "hook":
            out.append(f'<text {a}><tspan fill="{ARCH_BLUE}" font-weight="700">:: </tspan>'
                       f'<tspan fill="{t["text"]}" font-weight="700">{escape(val[3:])}</tspan></text>')
        elif kind == "bar":
            i, name = val
            fill_dur = 0.9
            out.append(f'<text {a} fill="{t["text"]}">({i + 1}/{len(PKGS)}) installing {escape(name)}</text>')
            cid = f"bar{i}"
            out.append(f'<clipPath id="{cid}"><rect x="{bar_x}" y="{y - 14}" width="0" height="20">'
                       f'<animate attributeName="width" from="0" to="{bar_w}" begin="{t_now:.2f}s" dur="{fill_dur}s" fill="freeze"/>'
                       f'</rect></clipPath>')
            out.append(f'<text class="l" style="{d}" x="{bar_x - 10}" y="{y}" fill="{t["dim"]}">[</text>')
            out.append(f'<text class="l" style="{d}" x="{bar_x}" y="{y}" textLength="{bar_w}" lengthAdjust="spacingAndGlyphs" fill="{t["dim"]}">{"-" * bar_cells}</text>')
            out.append(f'<rect x="{bar_x}" y="{y - 14}" width="{bar_w}" height="20" fill="{t["panel"]}" clip-path="url(#{cid})"/>')
            out.append(f'<text x="{bar_x}" y="{y}" textLength="{bar_w}" lengthAdjust="spacingAndGlyphs" fill="{t["key"]}" font-size="14.5" font-weight="700" clip-path="url(#{cid})">{"#" * bar_cells}</text>')
            out.append(f'<text class="l" style="{d}" x="{bar_x + bar_w + 4}" y="{y}" fill="{t["dim"]}">]</text>')
            out.append(f'<text class="l" style="animation-delay:{t_now + fill_dur:.2f}s" x="{bar_x + bar_w + 22}" y="{y}" fill="{t["value"]}">100%</text>')
            t_now += fill_dur
        t_now += 0 if kind == "gap" else step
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
        (ASSETS / f"pacman-{theme}.svg").write_text(pacman(theme), encoding="utf-8")
        for b in BUTTONS:
            (ASSETS / f"btn-{b}-{theme}.svg").write_text(button(b, theme), encoding="utf-8")
    import visuals  # imported here because visuals.py imports from this file
    visuals.build_all()
    print("built", len(list(ASSETS.glob("*.svg"))), "svgs")


if __name__ == "__main__":
    main()
