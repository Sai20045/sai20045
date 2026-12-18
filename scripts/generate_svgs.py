"""Generate the animated SVG assets for the profile README.

Usage (from the repo root):  python scripts/generate_svgs.py .
Edit the text constants below and re-run to update the images.

Design: "bento grid" cards on a deep-navy canvas, blue -> teal accent,
amber for anything live. Every element is visible by default; animations
only add motion, so the images still read well if animation is paused.
"""
import math
import random
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

# ── palette ──
BG, PANEL, PANEL2, LINE = "#070A12", "#0E1322", "#141B2E", "#222B45"
INK, MUTED, DIM = "#F3F6FC", "#9AA4BF", "#5B6585"
A, B, LIVE = "#3B82F6", "#2DD4BF", "#FBBF24"

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', SFMono-Regular, Consolas, 'Liberation Mono', monospace"

NAME = "Sai Pradeep S"
INITIALS = "SP"
ROLE = "Full Stack Developer"
LATEST_ORG = "Saveyoo"
LATEST_ROLE = "Full Stack Developer Intern"
LATEST_DATES = "Sep — Dec 2026"


def esc(t):
    return t.replace("&", "&amp;")


def defs_common():
    return f"""
    <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{A}"/><stop offset="1" stop-color="{B}"/>
    </linearGradient>
    <linearGradient id="shimmer" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{INK}"/><stop offset="0.35" stop-color="{INK}"/>
      <stop offset="0.5" stop-color="{B}"/><stop offset="0.65" stop-color="{INK}"/><stop offset="1" stop-color="{INK}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0" dur="4.5s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="ab" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{A}"/><stop offset="0.5" stop-color="{B}"/><stop offset="1" stop-color="{A}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;0 0" dur="5s" repeatCount="indefinite"/>
    </linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="#FFFFFF" stroke-opacity="0.045"/>
    </pattern>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="70"/></filter>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <style>
      .sans {{ font-family: {SANS}; }}
      .mono {{ font-family: {MONO}; }}
    </style>"""


def canvas(w, h, seed):
    """Deep-navy canvas, faint line grid, two slow drifting glows."""
    rnd = random.Random(seed)
    a, b = rnd.uniform(0.1, 0.3), rnd.uniform(0.6, 0.9)
    return f"""
    <rect width="{w}" height="{h}" fill="{BG}"/>
    <g filter="url(#soft)">
      <ellipse rx="{w * .22:.0f}" ry="{h * .45:.0f}" fill="{A}" opacity="0.26">
        <animate attributeName="cx" values="{w * a:.0f};{w * (a + .25):.0f};{w * a:.0f}" dur="18s" repeatCount="indefinite"/>
        <animate attributeName="cy" values="{h * .2:.0f};{h * .8:.0f};{h * .2:.0f}" dur="22s" repeatCount="indefinite"/>
      </ellipse>
      <ellipse rx="{w * .18:.0f}" ry="{h * .4:.0f}" fill="{B}" opacity="0.15">
        <animate attributeName="cx" values="{w * b:.0f};{w * (b - .2):.0f};{w * b:.0f}" dur="20s" repeatCount="indefinite"/>
        <animate attributeName="cy" values="{h * .9:.0f};{h * .2:.0f};{h * .9:.0f}" dur="17s" repeatCount="indefinite"/>
      </ellipse>
    </g>
    <rect width="{w}" height="{h}" fill="url(#grid)"/>"""


def tile(x, y, w, h, rx=22, live=False):
    """A bento tile. live=True adds a light sweeping around its border."""
    per = 2 * (w + h)
    sweep = ""
    if live:
        sweep = f"""
      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="url(#brand)" stroke-width="1.6" stroke-dasharray="{per * .22:.0f} {per * .78:.0f}" stroke-linecap="round">
        <animate attributeName="stroke-dashoffset" values="0;-{per:.0f}" dur="8s" repeatCount="indefinite"/>
      </rect>"""
    return f"""
    <g>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{PANEL}" fill-opacity="0.85" stroke="{LINE}"/>{sweep}
    </g>"""


def pulse_dot(cx, cy, col=LIVE, r=4.5):
    return f"""<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>
      <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="2">
        <animate attributeName="r" values="{r};{r * 3}" dur="1.8s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.9;0" dur="1.8s" repeatCount="indefinite"/>
      </circle>"""


def label(x, y, text, col=DIM, anchor="start"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="mono" font-size="11.5" font-weight="700" '
            f'letter-spacing="3" fill="{col}">{esc(text)}</text>')


def chip_w(text, size=13):
    return 30 + len(text) * size * 0.62


def write(name, body):
    (ASSETS / name).write_text(body.strip() + "\n", encoding="utf-8")
    print(f"wrote {name:20} {len(body) / 1024:6.1f} KB")


# ═════════════════════════════ HERO (bento) ═════════════════════════════
W, H = 1200, 480

# commit-graph squares in the intro tile
rnd = random.Random(7)
squares = ""
for col in range(9):
    for row in range(4):
        x, y = 1004 + col * 17, 56 + row * 17
        dur, beg = rnd.uniform(2.5, 5), rnd.uniform(0, 5)
        hi = rnd.choice([A, A, B, LIVE])
        squares += (f'<rect x="{x}" y="{y}" width="13" height="13" rx="3.5" fill="{hi}" opacity="0.15">'
                    f'<animate attributeName="opacity" values="0.12;0.9;0.12" dur="{dur:.1f}s" begin="-{beg:.1f}s" repeatCount="indefinite"/></rect>')

# monogram tile: orbiting dots around the initials
MCX, MCY = 174, 214
orbit = ""
for i, (r, d, col) in enumerate([(104, 14, A), (104, 14, B), (126, 22, LIVE), (82, 10, B)]):
    start = i * 90
    orbit += (f'<g><circle cx="{MCX + r}" cy="{MCY}" r="{5 if i < 3 else 3.5}" fill="{col}" filter="url(#glow)"/>'
              f'<animateTransform attributeName="transform" type="rotate" from="{start} {MCX} {MCY}" '
              f'to="{start + (360 if i % 2 == 0 else -360)} {MCX} {MCY}" dur="{d}s" repeatCount="indefinite"/></g>')

# browser mock with a scrolling dashboard (latest-role tile)
BX, BY, BW, BH = 612, 272, 120, 164
rows = ""
pitch = 22
for i in range(16):  # 8 unique rows drawn twice for a seamless loop
    ry = BY + 40 + i * pitch
    col = [A, B, LIVE, A, B, A, LIVE, B][i % 8]
    rows += (f'<rect x="{BX + 8}" y="{ry}" width="{BW - 16}" height="16" rx="4" fill="{PANEL2}" stroke="{LINE}"/>'
             f'<circle cx="{BX + 17}" cy="{ry + 8}" r="3.5" fill="{col}" opacity="0.9"/>'
             f'<rect x="{BX + 25}" y="{ry + 5}" width="{34 + (i * 13) % 26}" height="4" rx="2" fill="{MUTED}" opacity="0.55"/>'
             f'<rect x="{BX + BW - 34}" y="{ry + 5}" width="18" height="6" rx="3" fill="{col}" opacity="0.35"/>')

# stack chips with a highlight that travels chip to chip
stack_rows = [["React.js", "Node.js", "Express"], ["Python", "Django", "FastAPI"], ["PostgreSQL", "TypeScript", "Tailwind"]]
dotcol = {"React.js": "#61DAFB", "Node.js": "#8CC84B", "Express": "#E5E7EB", "Python": "#FFD43B",
          "Django": "#44B78B", "FastAPI": "#05998B", "PostgreSQL": "#699ECA", "TypeScript": "#3178C6",
          "Tailwind": "#38BDF8"}
chips, k, n = "", 0, 9
for r, row in enumerate(stack_rows):
    x = 790
    for name in row:
        w = chip_w(name)
        y = 318 + r * 42
        chips += f"""
      <g>
        <rect x="{x}" y="{y}" width="{w:.0f}" height="32" rx="10" fill="{PANEL2}" stroke="{LINE}"/>
        <rect x="{x}" y="{y}" width="{w:.0f}" height="32" rx="10" fill="none" stroke="url(#brand)" stroke-width="1.5" opacity="0">
          <animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.06;0.16;1" dur="{n * 0.7:.1f}s" begin="{k * 0.7:.1f}s" repeatCount="indefinite"/>
        </rect>
        <circle cx="{x + 15}" cy="{y + 16}" r="4" fill="{dotcol[name]}"/>
        <text x="{x + 25}" y="{y + 20.5}" class="mono" font-size="13" font-weight="600" fill="{INK}">{name}</text>
      </g>"""
        x += w + 9
        k += 1

hero = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME}, {ROLE}">
  <defs>{defs_common()}
    <clipPath id="card"><rect width="{W}" height="{H}" rx="30"/></clipPath>
    <clipPath id="screen"><rect x="{BX + 3}" y="{BY + 30}" width="{BW - 6}" height="{BH - 33}" rx="8"/></clipPath>
    <radialGradient id="core"><stop offset="0" stop-color="{A}" stop-opacity="0.35"/><stop offset="1" stop-color="{A}" stop-opacity="0"/></radialGradient>
  </defs>
  <g clip-path="url(#card)">
    {canvas(W, H, 1)}

    <!-- A · monogram -->
    {tile(24, 24, 300, 432)}
    <circle cx="{MCX}" cy="{MCY}" r="120" fill="url(#core)">
      <animate attributeName="r" values="105;128;105" dur="4s" repeatCount="indefinite"/>
    </circle>
    <circle cx="{MCX}" cy="{MCY}" r="104" fill="none" stroke="{LINE}" stroke-width="1.5"/>
    <circle cx="{MCX}" cy="{MCY}" r="126" fill="none" stroke="{LINE}" stroke-dasharray="3 7"/>
    <circle cx="{MCX}" cy="{MCY}" r="82" fill="{PANEL2}" stroke="url(#brand)" stroke-width="2.5"/>
    <circle cx="{MCX}" cy="{MCY}" r="92" fill="none" stroke="url(#brand)" stroke-width="1.5" stroke-dasharray="40 18" opacity="0.7">
      <animateTransform attributeName="transform" type="rotate" from="0 {MCX} {MCY}" to="360 {MCX} {MCY}" dur="24s" repeatCount="indefinite"/>
    </circle>
    {orbit}
    <text x="{MCX}" y="{MCY + 24}" text-anchor="middle" class="sans" font-size="68" font-weight="800" letter-spacing="-2" fill="url(#ab)">{INITIALS}</text>
    <g>
      <rect x="40" y="40" width="112" height="28" rx="14" fill="{BG}" fill-opacity="0.65" stroke="#FFFFFF" stroke-opacity="0.15"/>
      <text x="96" y="58.5" text-anchor="middle" class="mono" font-size="11" font-weight="700" letter-spacing="1.5" fill="{INK}">CHENNAI · IN</text>
    </g>
    <g>
      <rect x="40" y="408" width="200" height="32" rx="16" fill="{BG}" fill-opacity="0.75" stroke="{LIVE}" stroke-opacity="0.55"/>
      {pulse_dot(60, 424)}
      <text x="74" y="428.5" class="sans" font-size="13" font-weight="700" fill="{INK}">Open to opportunities</text>
    </g>

    <!-- B · intro -->
    {tile(340, 24, 836, 212, live=True)}
    {label(372, 70, "// HELLO WORLD, I'M", B)}
    <text x="368" y="138" class="sans" font-size="66" font-weight="800" letter-spacing="-1.5" fill="url(#shimmer)">{NAME}</text>
    <text x="372" y="178" class="sans" font-size="22" font-weight="700" fill="{INK}">{ROLE}<tspan fill="{DIM}" font-weight="500">  /  React.js · Node.js · Python</tspan></text>
    <text x="372" y="212" class="mono" font-size="13.5" fill="{MUTED}">&gt; building fast, reliable full-stack web apps<tspan fill="{B}">_<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1s" repeatCount="indefinite"/></tspan></text>
    {squares}
    {label(1004, 145, "COMMITTING DAILY")}

    <!-- C · latest role -->
    {tile(340, 252, 410, 204)}
    {pulse_dot(374, 287)}
    {label(388, 291, "LATEST ROLE", LIVE)}
    <text x="370" y="350" class="sans" font-size="46" font-weight="800" letter-spacing="-1" fill="url(#ab)">{LATEST_ORG}</text>
    <text x="372" y="380" class="sans" font-size="15.5" font-weight="600" fill="{INK}">{LATEST_ROLE}</text>
    <g>
      <rect x="372" y="402" width="96" height="26" rx="13" fill="{LIVE}" fill-opacity="0.1" stroke="{LIVE}" stroke-opacity="0.6"/>
      <text x="420" y="419.5" text-anchor="middle" class="mono" font-size="11.5" font-weight="700" fill="{LIVE}">INTERNSHIP</text>
      <text x="480" y="419.5" class="mono" font-size="12" fill="{MUTED}">{LATEST_DATES}</text>
    </g>
    <!-- browser window -->
    <g>
      <rect x="{BX}" y="{BY}" width="{BW}" height="{BH}" rx="12" fill="{BG}" stroke="{LINE}" stroke-width="2"/>
      <circle cx="{BX + 12}" cy="{BY + 13}" r="3.2" fill="#FF5F57"/>
      <circle cx="{BX + 23}" cy="{BY + 13}" r="3.2" fill="#FEBC2E"/>
      <circle cx="{BX + 34}" cy="{BY + 13}" r="3.2" fill="#28C840"/>
      <rect x="{BX + 44}" y="{BY + 8}" width="{BW - 54}" height="10" rx="5" fill="{PANEL2}"/>
      <line x1="{BX}" y1="{BY + 26}" x2="{BX + BW}" y2="{BY + 26}" stroke="{LINE}"/>
      <g clip-path="url(#screen)">
        <rect x="{BX + 8}" y="{BY + 32}" width="{BW - 16}" height="0" fill="none"/>
        <g>{rows}
          <animateTransform attributeName="transform" type="translate" values="0 0;0 -{pitch * 8}" dur="8s" repeatCount="indefinite"/>
        </g>
      </g>
    </g>

    <!-- D · stack -->
    {tile(766, 252, 410, 204)}
    {label(792, 291, "TECH STACK")}
    {chips}

    <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="30" fill="none" stroke="{LINE}"/>
  </g>
</svg>
"""
write("hero.svg", hero)


# ═════════════════════════════ SECTION HEADERS ═════════════════════════════
def section(num, title, sub, fname):
    t = esc(title)
    tw = len(title) * 16.5
    x0 = 76 + tw + 24
    seg = 1150 - x0
    body = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="84" viewBox="0 0 1200 84" role="img" aria-label="{t}">
  <defs>{defs_common()}</defs>
  <rect x="2" y="20" width="56" height="32" rx="16" fill="url(#brand)"/>
  <text x="30" y="41.5" text-anchor="middle" class="mono" font-size="14" font-weight="800" fill="#FFFFFF">{num}</text>
  <text x="76" y="47" class="sans" font-size="29" font-weight="800" letter-spacing="-0.5" fill="url(#ab)">{t}</text>
  <text x="78" y="73" class="mono" font-size="12.5" fill="#8B93AD">{esc(sub)}</text>
  <line x1="{x0:.0f}" y1="36" x2="1150" y2="36" stroke="#8B93AD" stroke-opacity="0.3" stroke-width="1.5"/>
  <line x1="{x0:.0f}" y1="36" x2="1150" y2="36" stroke="url(#brand)" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="90 {seg:.0f}">
    <animate attributeName="stroke-dashoffset" values="90;-{seg:.0f}" dur="3.2s" repeatCount="indefinite"/>
  </line>
  <rect x="1160" y="26" width="20" height="20" rx="6" fill="none" stroke="url(#brand)" stroke-width="2">
    <animateTransform attributeName="transform" type="rotate" values="0 1170 36;90 1170 36;90 1170 36" keyTimes="0;0.3;1" dur="2.4s" repeatCount="indefinite"/>
  </rect>
</svg>
"""
    write(fname, body)


for args in [
    ("01", "About Me", "who I am", "h-about.svg"),
    ("02", "Experience", "where I've worked", "h-experience.svg"),
    ("03", "Achievements", "recognition along the way", "h-awards.svg"),
    ("04", "Tech Stack", "the tools I reach for every day", "h-stack.svg"),
    ("05", "Featured Projects", "things I've built and shipped", "h-projects.svg"),
    ("06", "Education & Certifications", "foundations and continuous learning", "h-education.svg"),
    ("07", "GitHub Analytics", "my activity on GitHub", "h-stats.svg"),
    ("08", "Let's Connect", "always happy to talk tech", "h-connect.svg"),
]:
    section(*args)


# ═════════════════════════════ EXPERIENCE CARDS ═════════════════════════════
def exp_card(x, latest, kind, role, org, dates, tags):
    w, y, h = 560, 24, 232
    tag_svg, tx = "", x + 32
    for t in tags:
        tw = chip_w(t, 12)
        tag_svg += (f'<rect x="{tx:.0f}" y="{y + 168}" width="{tw:.0f}" height="28" rx="9" fill="{PANEL2}" stroke="{LINE}"/>'
                    f'<text x="{tx + tw / 2:.0f}" y="{y + 186.5}" text-anchor="middle" class="mono" font-size="12" font-weight="600" fill="{INK}">{esc(t)}</text>')
        tx += tw + 8
    head = (f'{pulse_dot(x + 38, y + 40)}{label(x + 52, y + 44, kind, LIVE)}' if latest
            else f'<circle cx="{x + 38}" cy="{y + 40}" r="4.5" fill="{DIM}"/>{label(x + 52, y + 44, kind)}')
    org_fill = "url(#ab)" if latest else INK
    return f"""
    {tile(x, y, w, h, live=latest)}
    {head}
    <text x="{x + w - 32}" y="{y + 44}" text-anchor="end" class="mono" font-size="12.5" fill="{MUTED}">{dates}</text>
    <text x="{x + 30}" y="{y + 102}" class="sans" font-size="40" font-weight="800" letter-spacing="-1" fill="{org_fill}">{esc(org)}</text>
    <text x="{x + 32}" y="{y + 138}" class="sans" font-size="17" font-weight="600" fill="{MUTED}">{esc(role)}</text>
    {tag_svg}"""


EW, EH = 1200, 280
experience = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{EW}" height="{EH}" viewBox="0 0 {EW} {EH}" role="img" aria-label="Experience: Full Stack Developer Intern at Saveyoo Technologies (Sep to Dec 2026); Full Stack Developer Intern at Virtusa (Mar to May 2026)">
  <defs>{defs_common()}
    <clipPath id="c"><rect width="{EW}" height="{EH}" rx="30"/></clipPath>
  </defs>
  <g clip-path="url(#c)">
    {canvas(EW, EH, 2)}
    {exp_card(24, True, "LATEST · INTERNSHIP", "Full Stack Developer Intern · Remote", "Saveyoo", "Sep — Dec 2026", ["React.js", "TypeScript", "Node.js", "Express", "PostgreSQL"])}
    {exp_card(616, False, "INTERNSHIP", "Full Stack Developer Intern · Remote", "Virtusa", "Mar — May 2026", ["Python", "Django", "React.js", "SQL", "Bootstrap"])}
    <circle cx="600" cy="140" r="14" fill="{BG}" stroke="{LINE}"/>
    <path d="M 605 134 L 597 140 L 605 146" fill="none" stroke="{B}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
      <animateTransform attributeName="transform" type="translate" values="2 0;-2 0;2 0" dur="1.6s" repeatCount="indefinite"/>
    </path>
    <rect x="1" y="1" width="{EW - 2}" height="{EH - 2}" rx="30" fill="none" stroke="{LINE}"/>
  </g>
</svg>
"""
write("experience.svg", experience)


# ═════════════════════════════ TECH-STACK MARQUEE ═════════════════════════════
row1 = [("Python", "#FFD43B"), ("JavaScript", "#F7DF1E"), ("TypeScript", "#3178C6"), ("React.js", "#61DAFB"),
        ("Node.js", "#8CC84B"), ("Express.js", "#E5E7EB"), ("Django", "#44B78B"), ("FastAPI", "#05998B"),
        ("HTML5", "#E34F26"), ("CSS3", "#2965F1")]
row2 = [("PostgreSQL", "#699ECA"), ("MySQL", "#4479A1"), ("MongoDB", "#47A248"), ("Tailwind CSS", "#38BDF8"),
        ("Bootstrap", "#7952B3"), ("REST APIs", B), ("Swagger", "#85EA2D"), ("Git", "#F05032"),
        ("Figma", "#F24E1E"), ("Vercel", "#FFFFFF")]


def marquee_row(items, y, dur, reverse):
    out, x = "", 0
    for _ in range(2):
        for name, col in items:
            w = 46 + len(name) * 9.8
            out += (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="44" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
                    f'<circle cx="{x + 22:.0f}" cy="{y + 22}" r="5.5" fill="{col}"/>'
                    f'<text x="{x + 36:.0f}" y="{y + 27.5}" class="mono" font-size="15" font-weight="600" fill="{INK}">{name}</text>')
            x += w + 14
    half = x / 2
    vals = f"-{half:.0f} 0;0 0" if reverse else f"0 0;-{half:.0f} 0"
    return f'<g>{out}<animateTransform attributeName="transform" type="translate" values="{vals}" dur="{dur}s" repeatCount="indefinite"/></g>'


MW, MH = 1200, 164
marquee = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{MW}" height="{MH}" viewBox="0 0 {MW} {MH}" role="img" aria-label="Tech stack: Python, JavaScript, TypeScript, React.js, Node.js, Express.js, Django, FastAPI, PostgreSQL, MySQL, MongoDB, Tailwind CSS and more">
  <defs>{defs_common()}
    <clipPath id="c"><rect width="{MW}" height="{MH}" rx="26"/></clipPath>
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.1" stop-color="#fff"/>
      <stop offset="0.9" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <mask id="edges"><rect width="{MW}" height="{MH}" fill="url(#edge)"/></mask>
  </defs>
  <g clip-path="url(#c)">
    {canvas(MW, MH, 3)}
    <g mask="url(#edges)">
      {marquee_row(row1, 22, 34, False)}
      {marquee_row(row2, 96, 38, True)}
    </g>
    <rect x="1" y="1" width="{MW - 2}" height="{MH - 2}" rx="26" fill="none" stroke="{LINE}"/>
  </g>
</svg>
"""
write("stack-marquee.svg", marquee)


# ═════════════════════════════ FOOTER ═════════════════════════════
FW, FH = 1200, 190
wave = ""
for i in range(44):
    x = 600 - 43 * 12 + i * 24
    wave += (f'<rect x="{x - 5}" y="146" width="10" height="10" rx="3" fill="url(#brand)" opacity="0.2">'
             f'<animate attributeName="opacity" values="0.15;1;0.15" dur="2.6s" begin="{i * 0.06:.2f}s" repeatCount="indefinite"/></rect>')
footer = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{FW}" height="{FH}" viewBox="0 0 {FW} {FH}" role="img" aria-label="Thanks for stopping by">
  <defs>{defs_common()}
    <clipPath id="c"><rect width="{FW}" height="{FH}" rx="30"/></clipPath>
  </defs>
  <g clip-path="url(#c)">
    {canvas(FW, FH, 4)}
    <text x="600" y="78" text-anchor="middle" class="sans" font-size="38" font-weight="800" letter-spacing="-1" fill="url(#shimmer)">Thanks for stopping by.</text>
    <text x="600" y="112" text-anchor="middle" class="mono" font-size="14" fill="{MUTED}">let's build something useful together<tspan fill="{B}">_<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1s" repeatCount="indefinite"/></tspan></text>
    {wave}
    <rect x="1" y="1" width="{FW - 2}" height="{FH - 2}" rx="30" fill="none" stroke="{LINE}"/>
  </g>
</svg>
"""
write("footer.svg", footer)


# ═════════════════════════════ ACHIEVEMENT ═════════════════════════════
AWARD_TITLE = "Hackathon Finalist"
AWARD_EVENT = "Ujjain Mahakumbh Hackathon"
AWARD_BY = "Dept. of Science &amp; Technology, Govt. of Madhya Pradesh"
AWARD_YEAR = "2025"

AW, AH = 1200, 250
MX, MY = 170, 104  # medal centre
rnd = random.Random(11)
sparkles = ""
for _ in range(14):
    ang = rnd.uniform(0, 6.283)
    rr = rnd.uniform(92, 128)
    x, y = MX + math.cos(ang) * rr, MY + math.sin(ang) * rr * 0.85
    s_ = rnd.uniform(3, 7)
    col = rnd.choice([LIVE, B, A, "#FFFFFF"])
    d, b = rnd.uniform(1.6, 3.2), rnd.uniform(0, 3)
    sparkles += (f'<path d="M{x:.1f} {y - s_:.1f} Q{x:.1f} {y:.1f} {x + s_:.1f} {y:.1f} Q{x:.1f} {y:.1f} {x:.1f} {y + s_:.1f} '
                 f'Q{x:.1f} {y:.1f} {x - s_:.1f} {y:.1f} Q{x:.1f} {y:.1f} {x:.1f} {y - s_:.1f}Z" fill="{col}" opacity="0.2">'
                 f'<animate attributeName="opacity" values="0.1;1;0.1" dur="{d:.1f}s" begin="-{b:.1f}s" repeatCount="indefinite"/></path>')

# five-point star for the medal face
star = " ".join(
    f"{MX + (30 if i % 2 == 0 else 12.5) * math.sin(i * math.pi / 5):.1f},{MY - (30 if i % 2 == 0 else 12.5) * math.cos(i * math.pi / 5):.1f}"
    for i in range(10))

award = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{AW}" height="{AH}" viewBox="0 0 {AW} {AH}" role="img" aria-label="{AWARD_TITLE}, {AWARD_EVENT} {AWARD_YEAR}">
  <defs>{defs_common()}
    <clipPath id="c"><rect width="{AW}" height="{AH}" rx="30"/></clipPath>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FFE58A"/><stop offset="0.5" stop-color="#FFC233"/><stop offset="1" stop-color="#E08A00"/>
    </linearGradient>
    <radialGradient id="halo"><stop offset="0" stop-color="{LIVE}" stop-opacity="0.4"/><stop offset="1" stop-color="{LIVE}" stop-opacity="0"/></radialGradient>
  </defs>
  <g clip-path="url(#c)">
    {canvas(AW, AH, 6)}
    {tile(24, 24, AW - 48, AH - 48, live=True)}

    <!-- medal -->
    <circle cx="{MX}" cy="{MY}" r="105" fill="url(#halo)">
      <animate attributeName="r" values="90;112;90" dur="2.4s" repeatCount="indefinite"/>
    </circle>
    {sparkles}
    <path d="M{MX - 38} {MY + 40} L{MX - 52} {MY + 104} L{MX - 30} {MY + 92} L{MX - 18} {MY + 112} L{MX - 6} {MY + 52} Z" fill="{A}"/>
    <path d="M{MX + 38} {MY + 40} L{MX + 52} {MY + 104} L{MX + 30} {MY + 92} L{MX + 18} {MY + 112} L{MX + 6} {MY + 52} Z" fill="{B}"/>
    <circle cx="{MX}" cy="{MY}" r="62" fill="url(#gold)"/>
    <circle cx="{MX}" cy="{MY}" r="52" fill="{PANEL}"/>
    <circle cx="{MX}" cy="{MY}" r="57" fill="none" stroke="#FFF3C4" stroke-width="2" stroke-dasharray="6 8" opacity="0.8">
      <animateTransform attributeName="transform" type="rotate" from="0 {MX} {MY}" to="360 {MX} {MY}" dur="12s" repeatCount="indefinite"/>
    </circle>
    <polygon points="{star}" fill="{LIVE}" filter="url(#glow)">
      <animate attributeName="opacity" values="1;0.6;1;1;0.75;1" keyTimes="0;0.08;0.16;0.6;0.66;1" dur="2.2s" repeatCount="indefinite"/>
    </polygon>

    <!-- copy -->
    {pulse_dot(338, 82)}
    {label(352, 86, "NATIONAL HACKATHON · " + AWARD_YEAR, LIVE)}
    <text x="334" y="146" class="sans" font-size="48" font-weight="800" letter-spacing="-1.2" fill="url(#shimmer)">{AWARD_TITLE}</text>
    <text x="336" y="182" class="sans" font-size="19" font-weight="600" fill="{MUTED}"><tspan fill="url(#ab)" font-weight="800">{AWARD_EVENT}</tspan> · Certificate of Appreciation</text>
    <text x="336" y="208" class="mono" font-size="12.5" fill="{DIM}">{AWARD_BY}</text>
    <text x="1144" y="86" text-anchor="end" font-size="34">🏆</text>
    <rect x="1" y="1" width="{AW - 2}" height="{AH - 2}" rx="30" fill="none" stroke="{LINE}"/>
  </g>
</svg>
"""
write("award.svg", award)
