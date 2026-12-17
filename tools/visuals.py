"""Animated visuals: the night-sky banner, section dividers and project cards.
Called from build.py; edit CARDS below to change the project cards."""
import random
import textwrap
from xml.sax.saxutils import escape

from build import ARCH_BLUE, ARCH_PATH, ASSETS, FONT, THEMES, svg_open


def sparkle(cx, cy, r):
    """A 4-point star path centred on (cx, cy)."""
    k = r * 0.22
    return (f"M{cx} {cy - r}Q{cx + k} {cy - k} {cx + r} {cy}Q{cx + k} {cy + k} {cx} {cy + r}"
            f"Q{cx - k} {cy + k} {cx - r} {cy}Q{cx - k} {cy - k} {cx} {cy - r}Z")


# ---------------------------------------------------------------- banner
BANNER_CSS = """<style>
text { white-space: pre; }
.tw { animation: tw 3s ease-in-out infinite; }
@keyframes tw { 0%,100% { opacity: .15; } 50% { opacity: 1; } }
.sp { animation: sp 2.8s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
@keyframes sp { 0%,100% { transform: scale(.55) rotate(0deg); opacity: .5; } 50% { transform: scale(1) rotate(45deg); opacity: 1; } }
.draw { stroke-dasharray: 1; stroke-dashoffset: 1; animation: draw 2.6s ease-out .3s forwards; }
@keyframes draw { to { stroke-dashoffset: 0; } }
.fillin { opacity: 0; animation: fillin 1.2s ease-out 2.4s forwards; }
@keyframes fillin { to { opacity: 1; } }
.glow { animation: glow 4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
@keyframes glow { 0%,100% { opacity: .35; transform: scale(.92); } 50% { opacity: .75; transform: scale(1.08); } }
.shoot { opacity: 0; animation: shoot 7s linear 1.5s infinite; }
@keyframes shoot { 0% { transform: translate(0,0); opacity: 0; } 2% { opacity: 1; } 12% { transform: translate(-460px,230px); opacity: 0; } 100% { transform: translate(-460px,230px); opacity: 0; } }
.drift { animation: drift 16s ease-in-out infinite alternate; }
@keyframes drift { to { transform: translateX(-34px); } }
.caret { animation: blink 1.06s steps(1) infinite; }
@keyframes blink { 50% { opacity: 0; } }
.rise { opacity: 0; animation: rise .9s ease-out forwards; }
@keyframes rise { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: translateY(0); } }
</style>"""


def banner():
    w, h = 1040, 290
    rnd = random.Random(7)
    steps = 24
    vals = ";".join(str(round(600 * i / steps)) for i in range(steps + 1))
    keys = ";".join(f"{i / steps:.4f}" for i in range(steps + 1))
    out = [svg_open(w, h), BANNER_CSS, f"""<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060914"/><stop offset=".6" stop-color="#0d1838"/><stop offset="1" stop-color="#1a2456"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="{ARCH_BLUE}" stop-opacity=".9"/><stop offset="1" stop-color="{ARCH_BLUE}" stop-opacity="0"/></radialGradient>
<linearGradient id="name" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff6fae"/><stop offset=".55" stop-color="#f5c542"/><stop offset="1" stop-color="{ARCH_BLUE}"/></linearGradient>
<linearGradient id="trail" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="round"><rect width="{w}" height="{h}" rx="16"/></clipPath>
<clipPath id="type"><rect x="420" y="160" width="0" height="40"><animate attributeName="width" begin="1.4s" dur="2.6s" fill="freeze" calcMode="discrete" values="{vals}" keyTimes="{keys}"/></rect></clipPath>
</defs>
<g clip-path="url(#round)">
<rect width="{w}" height="{h}" fill="url(#sky)"/>"""]
    for _ in range(90):
        x, y, r = rnd.uniform(0, w), rnd.uniform(0, h * 0.72), rnd.choice([0.6, 0.8, 1, 1.3])
        out.append(f'<circle class="tw" style="animation-delay:{rnd.uniform(0, 3):.2f}s;animation-duration:{rnd.uniform(2, 4.5):.2f}s" '
                   f'cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff"/>')
    for x, y, r, c, d in [(330, 40, 9, "#ff6fae", 0), (980, 60, 7, "#f5c542", .7), (610, 28, 6, "#ffffff", 1.3),
                          (900, 150, 5, "#ff6fae", 1.9), (60, 30, 6, "#f5c542", 2.3), (760, 24, 8, ARCH_BLUE, .4)]:
        out.append(f'<path class="sp" style="animation-delay:{d}s" d="{sparkle(x, y, r)}" fill="{c}"/>')
    out.append('<g class="shoot"><line x1="880" y1="20" x2="960" y2="-20" stroke="url(#trail)" stroke-width="2" stroke-linecap="round" transform="rotate(180 920 0)"/></g>')
    out.append('<path d="M0 230 L90 170 L170 205 L260 140 L350 200 L430 160 L520 215 L610 150 L700 205 L790 135 L880 190 L960 150 L1040 185 L1040 290 L0 290Z" fill="#12305a" opacity=".85"/>')
    out.append('<g class="drift"><path d="M-40 262 L60 205 L140 240 L230 190 L330 250 L420 200 L500 245 L600 185 L690 240 L790 195 L880 250 L980 205 L1090 240 L1090 290 L-40 290Z" fill="#145a8c" opacity=".55"/></g>')
    out.append('<path d="M0 290 L0 268 L120 248 L240 272 L380 250 L520 276 L660 252 L800 274 L940 254 L1040 270 L1040 290Z" fill="#0a1530"/>')
    lx, ly, sc = 120, 36, 8.4
    out.append(f'<circle class="glow" cx="{lx + 12 * sc}" cy="{ly + 13 * sc}" r="{11 * sc}" fill="url(#halo)"/>')
    out.append(f'<g transform="translate({lx},{ly}) scale({sc})">'
               f'<path class="draw" pathLength="1" d="{ARCH_PATH}" fill="none" stroke="#7fd3ff" stroke-width="0.16" stroke-linejoin="round"/>'
               f'<path class="fillin" d="{ARCH_PATH}" fill="{ARCH_BLUE}"/></g>')
    out.append(f'<text class="rise" style="animation-delay:.6s" x="420" y="128" font-size="62" font-weight="800" fill="url(#name)">sarthak panda</text>')
    out.append('<text x="424" y="186" font-size="20" fill="#c9d1d9" clip-path="url(#type)">kernel &#183; cuda &#183; llm evals &#183; arch, btw</text>')
    out.append('<text class="rise" style="animation-delay:4.1s" x="424" y="222" font-size="14" fill="#8b949e">IIT Delhi CSE  //  New Delhi  //  ex-GenAI @ Goldman Sachs</text>')
    out.append("</g></svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- section divider
def divider(theme):
    t = THEMES[theme]
    w, h = 1040, 28
    return "\n".join([svg_open(w, h), """<style>
.pk { animation: pk 4.5s cubic-bezier(.6,0,.4,1) infinite; }
@keyframes pk { from { transform: translateX(0); } to { transform: translateX(1000px); } }
.sp { animation: sp 2.6s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
@keyframes sp { 50% { transform: rotate(45deg) scale(.7); } }
</style>""",
        f'<defs><linearGradient id="pkg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ARCH_BLUE}" stop-opacity="0"/><stop offset="1" stop-color="{ARCH_BLUE}"/></linearGradient></defs>',
        f'<line x1="20" y1="14" x2="{w / 2 - 22}" y2="14" stroke="{t["border"]}" stroke-width="1.5" stroke-dasharray="2 6" stroke-linecap="round"/>',
        f'<line x1="{w / 2 + 22}" y1="14" x2="{w - 20}" y2="14" stroke="{t["border"]}" stroke-width="1.5" stroke-dasharray="2 6" stroke-linecap="round"/>',
        f'<path class="sp" d="{sparkle(w / 2, 14, 9)}" fill="{t["key"]}"/>',
        '<g class="pk"><rect x="0" y="12.5" width="40" height="3" rx="1.5" fill="url(#pkg)"/><circle cx="40" cy="14" r="3" fill="#7fd3ff"/></g>',
        "</svg>"])


# ---------------------------------------------------------------- project cards
# (slug, title, description, tags, kind). kind picks the icon and status pill.
CARDS = [
    ("fmc", "floating-media-controller", "per-tab play, pause and volume for everything playing on Windows. on the Chrome and Firefox stores.", ["C#", ".NET 8", "MV3"], "pkg"),
    ("lbrs", "low-battery-red-screen", "paints every monitor red when you're about to die at 19%. 34 KB, restarts itself.", ["C", "Win32"], "pkg"),
    ("flowsim", "flowsim", "how many airport security lanes to open? a discrete-event sim answers with a cost.", ["C++20", "Docker"], "pkg"),
    ("site", "panda-sarthak.com", "my site, where the stack from user space down to the GPU is a scrollable 3D scene.", ["three.js"], "pkg"),
    ("gang", "gang_sched", "a Linux scheduling class that runs HPC thread gangs together. my own syscalls and IPIs.", ["C", "linux"], "kmod"),
    ("blk", "smart_blk", "blk-mq block driver with an async write cache you can resize live through /proc.", ["C", "blk-mq"], "kmod"),
    ("scan", "blelloch_scan", "CUDA matrix rearrangement on atomic histograms and shared-memory prefix scans.", ["CUDA"], "kmod"),
    ("tcp", "tcp_over_udp", "reliable transport over UDP, with Reno and Cubic fighting it out on Mininet.", ["Python", "Mininet"], "kmod"),
    ("cache", "cachesim", "m-way set-associative cache simulator with every write policy you'd want.", ["C++"], "kmod"),
    ("riscv", "riscv + fpga", "a RISC-V processor, plus a 3x3 image filter running on a Xilinx FPGA in VHDL.", ["Assembly", "VHDL"], "kmod"),
    ("pm25", "pm25-forecast", "forecasting Delhi's PM2.5 with Chronos, then benchmarking how fast it can serve.", ["Python", "Chronos"], "ml"),
    ("judge", "llm-as-judge", "my reading notes on LLM-as-a-judge, from before I built one at work.", ["notes"], "ml"),
    ("agent", "tiny-coding-agent", "a small coding agent in Python, built to see how the tool loop really works.", ["Python"], "ml"),
    ("lc", "leetcode-revision", "LeetCode sorted by pattern, every approach kept with short intuition notes.", ["C++"], "ml"),
]
STATUS = {"pkg": "installed", "kmod": "loaded", "ml": "converged"}

CARD_CSS = """<style>
text {{ white-space: pre; }}
.scan {{ animation: scan 5s ease-in-out {d}s infinite; }}
@keyframes scan {{ 0% {{ transform: translateX(-140px); }} 60%,100% {{ transform: translateX(520px); }} }}
.lid {{ animation: lid 2.4s ease-in-out {d}s infinite; transform-box: fill-box; transform-origin: left bottom; }}
@keyframes lid {{ 0%,55%,100% {{ transform: rotate(0); }} 70% {{ transform: translateY(-4px) rotate(-14deg); }} }}
.sp {{ opacity: 0; animation: sp 2.4s ease-in-out {d}s infinite; transform-box: fill-box; transform-origin: center; }}
@keyframes sp {{ 0%,55% {{ opacity: 0; transform: scale(.3); }} 72% {{ opacity: 1; transform: scale(1) rotate(45deg); }} 100% {{ opacity: 0; transform: scale(.3); }} }}
.beat {{ stroke-dasharray: 1; stroke-dashoffset: 1; animation: beat 1.8s linear {d}s infinite; }}
@keyframes beat {{ 70%,100% {{ stroke-dashoffset: 0; }} }}
.pulse {{ animation: pulse 1.8s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
@keyframes pulse {{ 50% {{ transform: scale(1.25); opacity: .7; }} }}
.led {{ animation: led 1.4s steps(1) {d}s infinite; }}
@keyframes led {{ 50% {{ opacity: .25; }} }}
</style>"""


def icon(kind, t):
    if kind == "pkg":  # a package whose lid pops open with a sparkle
        return (f'<g transform="translate(26,40)"><rect x="0" y="16" width="40" height="30" rx="4" fill="none" stroke="{ARCH_BLUE}" stroke-width="2.5"/>'
                f'<path d="M20 16v30" stroke="{ARCH_BLUE}" stroke-width="2"/>'
                f'<rect class="lid" x="-3" y="8" width="46" height="9" rx="3" fill="{ARCH_BLUE}"/>'
                f'<path class="sp" d="{sparkle(36, 0, 6)}" fill="{t["gold"]}"/></g>')
    if kind == "kmod":  # a chip with a heartbeat trace
        pins = "".join(f'<rect x="{6 + i * 10}" y="-6" width="3" height="6" fill="{t["dim"]}"/>'
                       f'<rect x="{6 + i * 10}" y="40" width="3" height="6" fill="{t["dim"]}"/>' for i in range(4))
        return (f'<g transform="translate(26,52)">{pins}<rect x="0" y="0" width="44" height="40" rx="5" fill="none" stroke="{ARCH_BLUE}" stroke-width="2.5"/>'
                f'<path class="beat" pathLength="1" d="M6 22h8l4-10 6 18 4-8h10" fill="none" stroke="{t["key"]}" stroke-width="2.2" stroke-linejoin="round"/></g>')
    # ml: two inputs firing signals into one node
    return (f'<g transform="translate(24,44)"><path d="M6 10L40 28M6 46L40 28" stroke="{t["border"]}" stroke-width="2"/>'
            f'<circle r="3.2" fill="{t["key"]}"><animateMotion dur="1.8s" repeatCount="indefinite" path="M6 10L40 28"/></circle>'
            f'<circle r="3.2" fill="{t["gold"]}"><animateMotion dur="1.8s" begin=".9s" repeatCount="indefinite" path="M6 46L40 28"/></circle>'
            f'<circle cx="6" cy="10" r="6" fill="{ARCH_BLUE}"/><circle cx="6" cy="46" r="6" fill="{ARCH_BLUE}"/>'
            f'<circle class="pulse" cx="40" cy="28" r="8" fill="{t["key"]}"/></g>')


def card(slug, title, desc, tags, kind, theme, delay):
    t = THEMES[theme]
    w, h = 500, 160
    out = [svg_open(w, h), CARD_CSS.format(d=delay),
           f'<defs><linearGradient id="g{slug}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ARCH_BLUE}" stop-opacity="0"/>'
           f'<stop offset=".5" stop-color="{ARCH_BLUE}"/><stop offset="1" stop-color="{t["key"]}"/></linearGradient>'
           f'<clipPath id="c{slug}"><rect width="{w}" height="{h}" rx="14"/></clipPath></defs>',
           f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="14" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
           f'<g clip-path="url(#c{slug})"><rect class="scan" x="0" y="{h - 3}" width="140" height="3" fill="url(#g{slug})"/></g>',
           icon(kind, t),
           f'<text x="96" y="42" font-size="19" font-weight="700" fill="{t["key"]}">{escape(title)}</text>']
    st = STATUS[kind]
    bw = 24 + len(st) * 7.3
    bx = w - 18 - bw
    out.append(f'<rect x="{bx}" y="24" width="{bw}" height="22" rx="11" fill="none" stroke="{t["ok"]}" stroke-opacity=".6"/>'
               f'<circle class="led" cx="{bx + 11}" cy="35" r="3.5" fill="{t["ok"]}"/>'
               f'<text x="{bx + 19}" y="39.5" font-size="12" fill="{t["ok"]}">{st}</text>')
    for i, line in enumerate(textwrap.wrap(desc, 46)[:3]):
        out.append(f'<text x="96" y="{70 + i * 20}" font-size="14" fill="{t["text"]}">{escape(line)}</text>')
    x = 96
    for tag in tags:
        tw = 16 + len(tag) * 7.3
        out.append(f'<rect x="{x}" y="{h - 32}" width="{tw}" height="20" rx="10" fill="{ARCH_BLUE}" fill-opacity=".14"/>'
                   f'<text x="{x + 8}" y="{h - 17.5}" font-size="12" fill="{ARCH_BLUE}">{escape(tag)}</text>')
        x += tw + 8
    out.append("</svg>")
    return "\n".join(out)


def build_all():
    (ASSETS / "banner.svg").write_text(banner(), encoding="utf-8")
    for theme in THEMES:
        (ASSETS / f"divider-{theme}.svg").write_text(divider(theme), encoding="utf-8")
        for i, c in enumerate(CARDS):
            (ASSETS / f"card-{c[0]}-{theme}.svg").write_text(card(*c, theme, delay=round(i * 0.37 % 2.2, 2)), encoding="utf-8")
