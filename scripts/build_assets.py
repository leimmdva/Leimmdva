"""Builds the SVG pieces of the profile README in assets/.

Every piece comes in a light and a dark version, picked in the README with
<picture> and prefers-color-scheme. Colors follow the logo: pink on peach for
light, lilac on navy for dark.

Run:  python3 scripts/build_assets.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": {
        "bg": "#fff6f2",
        "bg2": "#fde4e4",
        "card": "#fffaf8",
        "line": "#f3c9cd",
        "accent": "#ea9fa7",
        "accent_soft": "#f8d3d6",
        "ink": "#5e1a33",
        "muted": "#8a4a5e",
        "chip_bg": "#fbe1e3",
    },
    "dark": {
        "bg": "#1d1a33",
        "bg2": "#2a2247",
        "card": "#221d3b",
        "line": "#4a3a6b",
        "accent": "#e0a6d5",
        "accent_soft": "#7a5a9e",
        "ink": "#f6e6f3",
        "muted": "#c9b3d6",
        "chip_bg": "#3a2d58",
    },
}

SERIF = "Georgia, 'Iowan Old Style', 'Palatino Linotype', 'DejaVu Serif', serif"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, 'DejaVu Sans', sans-serif"

# Gentle twinkle, switched off for people who ask for less motion.
STYLE = """
<style>
  .tw { transform-box: fill-box; transform-origin: center; animation: tw 3.2s ease-in-out infinite; }
  .tw.d1 { animation-delay: .8s; } .tw.d2 { animation-delay: 1.6s; } .tw.d3 { animation-delay: 2.4s; }
  .fl { transform-box: fill-box; transform-origin: center; animation: fl 6s ease-in-out infinite; }
  @keyframes tw { 0%,100% { opacity: .35; transform: scale(.8); } 50% { opacity: 1; transform: scale(1.05); } }
  @keyframes fl { 0%,100% { transform: translateY(0) rotate(0deg); } 50% { transform: translateY(-4px) rotate(12deg); } }
  @media (prefers-reduced-motion: reduce) { .tw, .fl { animation: none; } }
</style>
"""


def sparkle(x, y, s, fill, cls="tw"):
    d = (f"M{x},{y - s} Q{x},{y} {x + s},{y} Q{x},{y} {x},{y + s} "
         f"Q{x},{y} {x - s},{y} Q{x},{y} {x},{y - s} Z")
    return f'<path class="{cls}" d="{d}" fill="{fill}"/>'


def flower(x, y, r, fill, center, cls="fl"):
    petals = "".join(
        f'<circle cx="{x + dx * r:.1f}" cy="{y + dy * r:.1f}" r="{r * 0.62:.1f}" fill="{fill}"/>'
        for dx, dy in [(0, -1), (0.95, -0.31), (0.59, 0.81), (-0.59, 0.81), (-0.95, -0.31)]
    )
    return f'<g class="{cls}">{petals}<circle cx="{x}" cy="{y}" r="{r * 0.42:.1f}" fill="{center}"/></g>'


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
            f"<title>{escape(title)}</title>{STYLE}{body}</svg>\n")


def text(x, y, s, size, fill, family=SANS, weight=400, italic=False, anchor="start", spacing=0):
    style = ' font-style="italic"' if italic else ""
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{style}{ls}>{escape(s)}</text>')


def hello(t):
    w, h = 860, 210
    body = f"""
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{t['bg']}"/><stop offset="1" stop-color="{t['bg2']}"/>
</linearGradient></defs>
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="28" fill="url(#g)" stroke="{t['line']}" stroke-width="2"/>
{sparkle(64, 52, 13, t['accent'])}
{sparkle(92, 82, 7, t['accent'], 'tw d2')}
{sparkle(800, 160, 12, t['accent'], 'tw d1')}
{sparkle(770, 186, 6, t['accent'], 'tw d3')}
{flower(790, 50, 11, t['accent_soft'], t['accent'])}
{flower(70, 166, 8, t['accent_soft'], t['accent'])}
{text(w / 2, 82, "hi, nice to meet you.", 40, t['ink'], SERIF, 400, True, "middle")}
{text(w / 2, 124, "I build mobile apps and small AI tools,", 19, t['muted'], anchor="middle")}
{text(w / 2, 151, "and I try hard to make them feel kind to use.", 19, t['muted'], anchor="middle")}
{text(w / 2, 186, "FLUTTER  ·  REACT  ·  A LOT OF POSTGRES  ·  ESKİŞEHİR", 12, t['accent'], weight=600, anchor="middle", spacing=2)}
"""
    return svg(w, h, body, "hi, nice to meet you. I build mobile apps and small AI tools.")


def divider(t):
    w, h = 860, 40
    body = f"""
<line x1="40" y1="20" x2="390" y2="20" stroke="{t['line']}" stroke-width="2" stroke-dasharray="2 8" stroke-linecap="round"/>
<line x1="470" y1="20" x2="820" y2="20" stroke="{t['line']}" stroke-width="2" stroke-dasharray="2 8" stroke-linecap="round"/>
{sparkle(408, 20, 7, t['accent'], 'tw d1')}
{flower(430, 20, 9, t['accent_soft'], t['accent'])}
{sparkle(452, 20, 7, t['accent'], 'tw d3')}
"""
    return svg(w, h, body, "")


CARDS = {
    "matrink": {
        "tag": "FLUTTER APP",
        "title": "MatrInk",
        "lines": ["Snap a photo of your handwriting and Gemini",
                  "reads it, next to your destiny matrix. My first",
                  "app on its way to the App Store and Play."],
        "stack": ["Flutter", "Supabase", "Gemini", "RevenueCat"],
    },
    "dayanak": {
        "tag": "RAG ASSISTANT",
        "title": "Dayanak",
        "lines": ["Answers questions on Turkish labor and data",
                  "law and shows the exact article it used.",
                  "Recall@5 went 0.776 to 0.812. I measured it."],
        "stack": ["FastAPI", "pgvector", "Next.js", "pytest"],
    },
    "proofpay": {
        "tag": "HACKATHON",
        "title": "ProofPay",
        "lines": ["An AI agent that holds a cleaner's payment",
                  "and releases it once the room photos match",
                  "the host's rules. Built for PayPal's hackathon."],
        "stack": ["Next.js", "PayPal API", "Gemini", "Drizzle"],
    },
    "portfolio": {
        "tag": "MY LITTLE CORNER",
        "title": "leylammdva.com",
        "lines": ["My portfolio, rebuilt from scratch this year.",
                  "Pre-rendered React in front, a small .NET API",
                  "behind it, and that girl up there as the logo."],
        "stack": ["React", "ASP.NET Core", "Postgres", "Vercel"],
    },
}


def card(t, c, flip):
    w, h = 420, 230
    chips, x = [], 28
    for s in c["stack"]:
        cw = 16 + len(s) * 7.4
        chips.append(f'<rect x="{x}" y="180" width="{cw:.0f}" height="26" rx="13" fill="{t["chip_bg"]}"/>'
                     + text(x + cw / 2, 197.5, s, 12, t["ink"], weight=600, anchor="middle"))
        x += cw + 8
    lines = "".join(text(28, 108 + i * 22, ln, 14.5, t["muted"]) for i, ln in enumerate(c["lines"]))
    deco = (sparkle(384, 40, 10, t["accent"]) + sparkle(362, 60, 5, t["accent"], "tw d2")) if not flip else \
        flower(382, 44, 9, t["accent_soft"], t["accent"])
    body = f"""
<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="22" fill="{t['card']}" stroke="{t['line']}" stroke-width="2"/>
{text(28, 40, c['tag'], 11, t['accent'], weight=700, spacing=1.6)}
{text(28, 74, c['title'], 26, t['ink'], SERIF, 400, True)}
{lines}{''.join(chips)}{deco}
"""
    return svg(w, h, body, f"{c['title']}: {' '.join(c['lines'])}")


def footer(t):
    w, h = 860, 90
    body = f"""
{sparkle(250, 40, 8, t['accent'], 'tw d1')}
{flower(612, 40, 9, t['accent_soft'], t['accent'])}
{text(w / 2, 42, "thanks for stopping by.", 22, t['ink'], SERIF, 400, True, "middle")}
{text(w / 2, 68, "come say hi, I really do read my messages", 13, t['muted'], anchor="middle")}
"""
    return svg(w, h, body, "thanks for stopping by.")


def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"hello-{name}.svg").write_text(hello(t), encoding="utf-8")
        (OUT / f"divider-{name}.svg").write_text(divider(t), encoding="utf-8")
        (OUT / f"footer-{name}.svg").write_text(footer(t), encoding="utf-8")
        for i, (key, c) in enumerate(CARDS.items()):
            (OUT / f"card-{key}-{name}.svg").write_text(card(t, c, i % 2 == 1), encoding="utf-8")
    print("wrote", len(list(OUT.glob("*.svg"))), "svg files to", OUT)


if __name__ == "__main__":
    main()
