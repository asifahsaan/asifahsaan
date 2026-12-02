"""Generate every vector asset of the profile (wordmark with atomic A, neural-network
divider, Ahsaan Labs card + lab buttons, interest icons, toolkit chips, contact buttons,
vector project figures). Pure Python, no dependencies.   python tools/gen_svgs.py"""
import math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets")
os.makedirs(A, exist_ok=True)
BG, DEEP, PANEL, LINE = "#080D17", "#050914", "#101B2C", "#27384E"
CY, SKY, TXT, MUT = "#38BDF8", "#7DD3FC", "#E2E8F0", "#A8B8CD"
FONT = "Segoe UI,Helvetica Neue,Arial,sans-serif"
MONO = "Consolas,Menlo,DejaVu Sans Mono,monospace"

def save(name, svg):
    path = os.path.join(A, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)

def svg(w, h, body, defs="", title=""):
    t = f"<title>{title}</title>" if title else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">{t}<defs>{defs}</defs>{body}</svg>')

# ---------------------------------------------------------------- wordmark
def wordmark():
    W, H, base, top, sw = 960, 190, 138, 66, 9
    h = base - top
    mid = (base + top) / 2
    glyph = {}
    glyph["A"] = lambda x: (f"M{x},{base} L{x+27},{top} L{x+54},{base} M{x+10},{base-h*.32} L{x+44},{base-h*.32}", 54)
    glyph["S"] = lambda x: (f"M{x+46},{top+10} C{x+40},{top-2} {x+4},{top-2} {x+4},{top+18} C{x+4},{mid} {x+46},{mid} {x+46},{base-18} C{x+46},{base+4} {x+8},{base+4} {x+2},{base-10}", 48)
    glyph["I"] = lambda x: (f"M{x+4},{top} L{x+4},{base}", 8)
    glyph["F"] = lambda x: (f"M{x+4},{base} L{x+4},{top} L{x+42},{top} M{x+4},{mid} L{x+34},{mid}", 42)
    glyph["H"] = lambda x: (f"M{x+4},{top} L{x+4},{base} M{x+46},{top} L{x+46},{base} M{x+4},{mid} L{x+46},{mid}", 50)
    glyph["N"] = lambda x: (f"M{x+4},{base} L{x+4},{top} L{x+46},{base} L{x+46},{top}", 50)
    word = "ASIF AHSAAN"
    gap = 30
    # measure
    total, pos = 0, []
    for ch in word:
        if ch == " ":
            total += 46
            pos.append(None)
            continue
        wd = glyph[ch](0)[1]
        pos.append((total, wd))
        total += wd + gap
    total -= gap
    x0 = (W - total) / 2
    paths, a_centre = [], None
    for i, ch in enumerate(word):
        if pos[i] is None:
            continue
        x, wd = pos[i]
        d = glyph[ch](x0 + x)[0]
        cls = ' class="nuc"' if i == 0 else ""
        paths.append(f'<path d="{d}"{cls}/>')
        if i == 0:
            a_centre = (x0 + x + wd / 2, mid + 4)
    cx, cy = a_centre
    rx, ry = 62, 24
    orbit = f"M{cx+rx},{cy} A{rx},{ry} 0 1 0 {cx-rx},{cy} A{rx},{ry} 0 1 0 {cx+rx},{cy}"
    orbs, els = "", ""
    for ang, dur, r in ((0, 3.0, 3.2), (60, 3.7, 3.2), (120, 2.6, 2.8)):
        orbs += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({ang} {cx} {cy})" class="orb"/>'
        els += (f'<g transform="rotate({ang} {cx} {cy})"><circle r="{r}" class="el"><animateMotion dur="{dur}s" repeatCount="indefinite" '
                f'path="{orbit}"/></circle></g>')
    defs = (f'<radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{CY}" stop-opacity=".55"/><stop offset="1" stop-color="{CY}" stop-opacity="0"/></radialGradient>'
            f'<filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter>')
    style = (f'<style>.w path{{fill:none;stroke:{TXT};stroke-width:{sw};stroke-linecap:round;stroke-linejoin:round}}'
             f'.w .nuc{{stroke:#fff}}.orb{{fill:none;stroke:{CY};stroke-width:1.1;opacity:.75}}.el{{fill:#D4F8FF;filter:url(#b)}}'
             f'.el2{{fill:#fff}}</style>')
    body = (f'{style}<rect width="{W}" height="{H}" fill="{DEEP}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="58" fill="url(#g)"><animate attributeName="opacity" values=".55;1;.55" dur="4s" repeatCount="indefinite"/></circle>'
            f'<g class="w">{"".join(paths)}</g>{orbs}'
            f'{els.replace(chr(34)+"el"+chr(34), chr(34)+"el"+chr(34))}'
            f'<line x1="{W/2-90}" y1="170" x2="{W/2+90}" y2="170" stroke="{LINE}" stroke-width="1"/>'
            f'<circle r="2.4" cy="170" fill="{CY}"><animate attributeName="cx" values="{W/2-90};{W/2+90};{W/2-90}" dur="6s" repeatCount="indefinite"/></circle>')
    save("wordmark.svg", svg(W, H, body, defs, "ASIF AHSAAN: wordmark with an atomic A"))

# ---------------------------------------------------------------- neural network divider
def network(name="network.svg", W=960, H=130):
    layers = [(70, [30, 65, 100]), (330, [18, 48, 82, 112]), (630, [30, 65, 100]), (890, [48, 82])]
    conns, neu = [], []
    for i, (x, ys) in enumerate(layers):
        for y in ys:
            neu.append(f'<circle cx="{x}" cy="{y}" r="7"/>')
            if i < len(layers) - 1:
                for y2 in layers[i + 1][1]:
                    conns.append(f'<line x1="{x}" y1="{y}" x2="{layers[i+1][0]}" y2="{y2}"/>')
    sig = ""
    paths = ["M70,30L330,82L630,30L890,82", "M70,100L330,18L630,100L890,48", "M70,65L330,48L630,65L890,48"]
    for k, d in enumerate(paths):
        sig += (f'<path d="{d}" pathLength="100" fill="none" stroke="{CY}" stroke-width="1.6" stroke-dasharray="6 94" stroke-linecap="round">'
                f'<animate attributeName="stroke-dashoffset" values="0;-100" dur="{3+k*.7}s" repeatCount="indefinite"/></path>')
    body = (f'<rect width="{W}" height="{H}" fill="{DEEP}"/><g stroke="#274660" stroke-width=".8">{"".join(conns)}</g>{sig}'
            f'<g stroke="#5699c3" stroke-width="1.3" fill="#10253b">{"".join(neu)}</g>')
    save(name, svg(W, H, body, "", "Animated neural network: input, hidden and output layers"))

def divider():
    W = 960
    body = (f'<line x1="0" y1="10" x2="{W}" y2="10" stroke="{LINE}"/>'
            f'<rect y="8" height="4" width="140" rx="2" fill="{CY}" opacity=".85"><animate attributeName="x" values="-140;{W}" dur="7s" repeatCount="indefinite"/></rect>')
    save("divider.svg", svg(W, 20, body, "", "divider"))

# ---------------------------------------------------------------- Ahsaan Labs card + buttons
def labs_card():
    W, H = 960, 220
    nodes = [(700, 60), (700, 110), (700, 160), (790, 45), (790, 90), (790, 135), (790, 180), (880, 85), (880, 135)]
    edges = ""
    for a in nodes[:3]:
        for b in nodes[3:7]:
            edges += f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>'
    for a in nodes[3:7]:
        for b in nodes[7:]:
            edges += f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>'
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="9"><animate attributeName="fill" values="#10253b;{CY};#10253b" dur="3.6s" begin="{i*.35}s" repeatCount="indefinite"/></circle>' for i, (x, y) in enumerate(nodes))
    body = (f'<rect width="{W}" height="{H}" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
            f'<g stroke="#274660" stroke-width=".9">{edges}</g><g stroke="#5699c3" stroke-width="1.2">{dots}</g>'
            f'<text x="34" y="52" fill="#789ac0" font-family="{FONT}" font-size="12" letter-spacing="3">FEATURED &#183; OPEN SOURCE</text>'
            f'<text x="34" y="100" fill="{TXT}" font-family="{FONT}" font-size="38" font-weight="700" letter-spacing="1">Ahsaan Labs</text>'
            f'<text x="34" y="132" fill="{SKY}" font-family="{FONT}" font-size="17">Interactive visual AI labs</text>'
            f'<text x="34" y="158" fill="{MUT}" font-family="{FONT}" font-size="14">Every calculation, step by step: free for students and teachers.</text>'
            f'<rect x="34" y="176" width="150" height="30" rx="6" fill="none" stroke="{CY}"/>'
            f'<text x="109" y="196" text-anchor="middle" fill="{SKY}" font-family="{FONT}" font-size="13">Open the labs &#8599;</text>')
    save("labs-card.svg", svg(W, H, body, "", "Ahsaan Labs: interactive visual AI labs"))

def lab_button(slug, label, sub, icon):
    W, H = 228, 108
    body = (f'<rect width="{W}" height="{H}" rx="12" fill="{PANEL}" stroke="{LINE}"/>{icon}'
            f'<text x="18" y="80" fill="{TXT}" font-family="{FONT}" font-size="16" font-weight="600">{label}</text>'
            f'<text x="18" y="98" fill="{MUT}" font-family="{FONT}" font-size="11.5">{sub}</text>')
    save(f"lab-{slug}.svg", svg(W, H, body, "", f"{label} lab"))

def lab_buttons():
    # neural network
    nn = ""
    L = [(26, [18, 38]), (56, [10, 28, 46]), (86, [18, 38])]
    for i, (x, ys) in enumerate(L):
        for y in ys:
            if i < 2:
                for y2 in L[i + 1][1]:
                    nn += f'<line x1="{x}" y1="{y+4}" x2="{L[i+1][0]}" y2="{y2+4}" stroke="#274660"/>'
    for i, (x, ys) in enumerate(L):
        for j, y in enumerate(ys):
            nn += f'<circle cx="{x}" cy="{y+4}" r="5.5" fill="#10253b" stroke="#5699c3"><animate attributeName="fill" values="#10253b;{CY};#10253b" dur="2.8s" begin="{(i*.5+j*.2):.1f}s" repeatCount="indefinite"/></circle>'
    lab_button("nn", "Neural Network", "forward &amp; backprop", nn)
    # CNN: stacked squares + sliding window
    cnn = ""
    for k in range(3):
        cnn += f'<rect x="{18+k*7}" y="{14+k*-3+8}" width="34" height="34" fill="#10253b" stroke="#5699c3"/>'
    cnn += f'<rect x="{82}" y="22" width="28" height="28" fill="#10253b" stroke="#5699c3"/>'
    cnn += f'<rect x="22" y="22" width="12" height="12" fill="none" stroke="{CY}" stroke-width="1.6"><animate attributeName="x" values="22;40;22" dur="3s" repeatCount="indefinite"/><animate attributeName="y" values="22;40;22" dur="3s" repeatCount="indefinite"/></rect>'
    cnn += f'<path d="M62 36 L78 36" stroke="{CY}" stroke-width="1.5" stroke-dasharray="3 4"><animate attributeName="stroke-dashoffset" values="0;-14" dur="1s" repeatCount="indefinite"/></path>'
    lab_button("cnn", "CNN", "convolution &amp; pooling", cnn)
    # RNN: loop
    rnn = ""
    for i in range(3):
        x = 28 + i * 34
        rnn += f'<circle cx="{x}" cy="38" r="10" fill="#10253b" stroke="#5699c3"><animate attributeName="fill" values="#10253b;{CY};#10253b" dur="3s" begin="{i*.8}s" repeatCount="indefinite"/></circle>'
        if i < 2:
            rnn += f'<path d="M{x+11} 38 L{x+23} 38" stroke="{CY}" stroke-width="1.5" stroke-dasharray="3 3"><animate attributeName="stroke-dashoffset" values="0;-12" dur="1s" repeatCount="indefinite"/></path>'
        rnn += f'<path d="M{x-6} 28 q6 -14 12 0" fill="none" stroke="#5699c3" stroke-width="1.2"/>'
    lab_button("rnn", "RNN", "memory through time", rnn)
    # LSTM: cell line + gates
    lstm = f'<rect x="20" y="14" width="90" height="48" rx="8" fill="#10253b" stroke="#5699c3"/><path d="M12 24 L118 24" stroke="{CY}" stroke-width="1.6" stroke-dasharray="4 4"><animate attributeName="stroke-dashoffset" values="0;-16" dur="1.4s" repeatCount="indefinite"/></path>'
    for i in range(3):
        lstm += f'<circle cx="{40+i*25}" cy="46" r="7" fill="#10253b" stroke="#7DD3FC"><animate attributeName="r" values="6;8.5;6" dur="2.4s" begin="{i*.5}s" repeatCount="indefinite"/></circle>'
    lab_button("lstm", "LSTM / GRU", "gates &amp; cell state", lstm)

# ---------------------------------------------------------------- interest icons (64x64)
def icon_wrap(name, body, title):
    save(f"icons/{name}.svg", svg(64, 64, f'<rect x="1" y="1" width="62" height="62" rx="14" fill="{PANEL}" stroke="{LINE}"/>{body}', "", title))

def icons():
    icon_wrap("healthcare", f'<path d="M8 34 H22 L27 20 L34 46 L40 28 L44 34 H56" fill="none" stroke="{CY}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" values="100;0;0;-100" keyTimes="0;.45;.8;1" dur="3.2s" repeatCount="indefinite"/></path>', "Healthcare AI")
    icon_wrap("vision", f'<rect x="14" y="16" width="36" height="32" rx="3" fill="none" stroke="#5699c3" stroke-width="1.6"/><circle cx="32" cy="32" r="8" fill="none" stroke="{SKY}" stroke-width="2"/><circle cx="32" cy="32" r="3" fill="{CY}"/><line x1="16" x2="48" y1="20" y2="20" stroke="{CY}" stroke-width="1.6" opacity=".9"><animate attributeName="y1" values="20;44;20" dur="3s" repeatCount="indefinite"/><animate attributeName="y2" values="20;44;20" dur="3s" repeatCount="indefinite"/></line>', "Computer Vision")
    icon_wrap("trust", f'<path d="M32 12 L50 19 V32 C50 42 42 49 32 53 C22 49 14 42 14 32 V19 Z" fill="#10253b" stroke="#5699c3" stroke-width="1.8"/><path d="M23 32 L30 39 L42 25" fill="none" stroke="{CY}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" pathLength="100" stroke-dasharray="100"><animate attributeName="stroke-dashoffset" values="100;0;0;100" keyTimes="0;.4;.85;1" dur="3.4s" repeatCount="indefinite"/></path>', "Trustworthy ML")
    nlp = ""
    for i, w in enumerate((34, 28, 38, 22)):
        nlp += f'<rect x="14" y="{16+i*10}" width="{w}" height="4" rx="2" fill="#35516b"/>'
    nlp += f'<rect x="14" y="16" width="34" height="4" rx="2" fill="{CY}" opacity=".0"><animate attributeName="opacity" values="0;.9;0" dur="3.2s" repeatCount="indefinite"/></rect><rect x="14" y="36" width="38" height="4" rx="2" fill="{CY}" opacity="0"><animate attributeName="opacity" values="0;0;.9;0" keyTimes="0;.4;.65;1" dur="3.2s" repeatCount="indefinite"/></rect>'
    icon_wrap("nlp", nlp, "Clinical NLP and text mining")
    icon_wrap("timeseries", f'<path d="M10 44 L20 36 L28 40 L38 24 L46 30 L54 16" fill="none" stroke="{CY}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" pathLength="100" stroke-dasharray="100"><animate attributeName="stroke-dashoffset" values="100;0;0;100" keyTimes="0;.55;.85;1" dur="3.6s" repeatCount="indefinite"/></path><path d="M10 50 H54" stroke="#35516b" stroke-width="1.2"/>', "Time-series learning")
    pts = [(20, 22), (26, 28), (22, 32), (42, 20), (46, 27), (40, 30), (30, 46), (36, 44), (33, 50)]
    rep = "".join(f'<circle cx="{x}" cy="{y}" r="2.8" fill="{SKY if i<3 else (CY if i<6 else "#5699c3")}"><animate attributeName="cy" values="{y};{y-3};{y}" dur="{2.4+i*.15:.2f}s" repeatCount="indefinite"/></circle>' for i, (x, y) in enumerate(pts))
    icon_wrap("repr", rep, "Representation learning")

# ---------------------------------------------------------------- toolkit chips
import re as _re
def _logo(n):
    s = open(os.path.join(ROOT, "tools", "logos", n + ".svg"), encoding="utf-8").read()
    return _re.search(r'<path d="([^"]+)"', s).group(1)
# Logos: simple-icons (CC0 data); the marks belong to their owners (Python, PyTorch, TensorFlow, OpenCV).
LOGOS = {"Python": _logo("python"), "PyTorch": _logo("pytorch"), "TensorFlow": _logo("tensorflow"), "OpenCV": _logo("opencv"), "SQL": "db"}

def chips(name, groups, W=940):
    from xml.sax.saxutils import escape as esc
    y, rows = 34, ""
    for title, items in groups:
        rows += f'<text x="26" y="{y}" fill="#789ac0" font-family="{FONT}" font-size="12" letter-spacing="2.5">{esc(title.upper())}</text>'
        y += 14
        x = 26
        for it in items:
            lg = LOGOS.get(it)
            w = 24 + len(it) * 9.2 + (14 if lg else 0)
            if x + w > W - 26:
                x = 26
                y += 40
            if lg == "db":
                mark = (f'<g fill="none" stroke="#A5D8EE" stroke-width="1.6"><ellipse cx="{x+14}" cy="{y+10}" rx="6" ry="2.6"/>'
                        f'<path d="M{x+8} {y+10} v10 c0 3.5 12 3.5 12 0 v-10 M{x+8} {y+15} c0 3.5 12 3.5 12 0"/></g>')
            elif lg:
                mark = f'<g transform="translate({x+7},{y+6}) scale(.75)" fill="#A5D8EE"><path d="{lg}"/></g>'
            else:
                mark = f'<circle cx="{x+13}" cy="{y+15}" r="3" fill="{CY}"/>'
            tx = x + (36 if lg else 24)
            rows += (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="30" rx="7" fill="{PANEL}" stroke="#36526d"/>{mark}'
                     f'<text x="{tx}" y="{y+20}" fill="#a5d8ef" font-family="{FONT}" font-size="13.5">{esc(it)}</text>')
            x += w + 10
        y += 56
    H = y - 6
    save(name, svg(W, H, f'<rect width="{W}" height="{H}" rx="14" fill="{BG}" stroke="{LINE}"/>{rows}', "", esc("Research toolkit: " + "; ".join(", ".join(i) for _, i in groups))))

# ---------------------------------------------------------------- contact buttons
def button(name, label, glyph, W=190):
    body = (f'<rect x=".5" y=".5" width="{W-1}" height="46" rx="10" fill="{PANEL}" stroke="#36526d"/>{glyph}'
            f'<text x="62" y="29" fill="{SKY}" font-family="{FONT}" font-size="15" font-weight="600">{label}</text>')
    save(name, svg(W, 47, body, "", label))

def buttons():
    mail = f'<rect x="20" y="14" width="26" height="19" rx="3" fill="none" stroke="{CY}" stroke-width="1.8"/><path d="M21 16 L33 26 L45 16" fill="none" stroke="{CY}" stroke-width="1.8"/>'
    gh = f'<path d="M28 15 L19 24 L28 33 M38 15 L47 24 L38 33" fill="none" stroke="{CY}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M35 12 L31 36" stroke="{SKY}" stroke-width="2" stroke-linecap="round"/>'
    labs = f'<path d="M29 12 h8 M31 12 v10 l-9 14 q-1 3 2 3 h18 q3 0 2 -3 l-9 -14 v-10" fill="none" stroke="{CY}" stroke-width="1.8" stroke-linejoin="round"/><circle cx="33" cy="33" r="2" fill="{CY}"><animate attributeName="cy" values="35;29;35" dur="2s" repeatCount="indefinite"/></circle>'
    web = f'<circle cx="33" cy="24" r="13" fill="none" stroke="{CY}" stroke-width="1.8"/><ellipse cx="33" cy="24" rx="5.5" ry="13" fill="none" stroke="{CY}" stroke-width="1.5"/><path d="M20 24 h26" stroke="{CY}" stroke-width="1.5"/>'
    button("btn-email.svg", "Email me", mail)
    button("btn-github.svg", "GitHub", gh)
    button("btn-labs.svg", "Ahsaan Labs", labs)
    button("btn-portfolio.svg", "Portfolio", web)

# ---------------------------------------------------------------- honours icon
def honour(name, glyph, title):
    save(name, svg(64, 64, f'<rect x="1" y="1" width="62" height="62" rx="14" fill="{PANEL}" stroke="{LINE}"/>{glyph}', "", title))

def honours():
    trophy = (f'<path d="M22 16 H42 V28 C42 35 37 39 32 39 C27 39 22 35 22 28 Z" fill="#10253b" stroke="{CY}" stroke-width="2"/>'
              f'<path d="M22 20 H15 q0 10 8 11 M42 20 H49 q0 10 -8 11" fill="none" stroke="#5699c3" stroke-width="1.8"/>'
              f'<path d="M32 39 V46 M25 48 H39" stroke="{CY}" stroke-width="2.4" stroke-linecap="round"/>'
              f'<path d="M32 21 l2 4.5 5 .6 -3.6 3.3 1 5 -4.4 -2.5 -4.4 2.5 1 -5 -3.6 -3.3 5 -.6 Z" fill="{SKY}" transform="scale(.6) translate(21 11)"><animate attributeName="opacity" values=".4;1;.4" dur="2.6s" repeatCount="indefinite"/></path>')
    honour("trophy.svg", trophy, "Award")
    cert = (f'<rect x="14" y="16" width="36" height="28" rx="3" fill="#10253b" stroke="#5699c3" stroke-width="1.8"/>'
            f'<path d="M20 25 H44 M20 31 H38" stroke="#35516b" stroke-width="2" stroke-linecap="round"/>'
            f'<circle cx="43" cy="42" r="6" fill="#10253b" stroke="{CY}" stroke-width="1.8"><animate attributeName="r" values="5.5;6.8;5.5" dur="2.8s" repeatCount="indefinite"/></circle>')
    honour("cert.svg", cert, "Certificate")

# ---------------------------------------------------------------- vector project figures
def fig_frame(w, h, body, title, extra=""):
    return svg(w, h, f'<rect width="{w}" height="{h}" rx="12" fill="{DEEP}" stroke="{LINE}"/>{body}', extra, title)

def proj_logo():
    W, H = 640, 330
    shelf = ""
    random.seed(7)
    shapes = ["circle", "tri", "hex", "sq", "bar"]
    cols = ["#12304a", "#163a58", "#0f2740", "#1b4466"]
    boxes = []
    for r in range(3):
        y = 50 + r * 92
        shelf += f'<rect x="24" y="{y+62}" width="592" height="5" rx="2" fill="#27384E"/>'
        x = 36
        for c in range(7):
            pw = random.randint(58, 72)
            ph = random.randint(44, 58)
            shelf += f'<rect x="{x}" y="{y+62-ph}" width="{pw}" height="{ph}" rx="5" fill="{random.choice(cols)}" stroke="#2c5a80"/>'
            lx, ly = x + pw / 2, y + 62 - ph / 2
            sh = random.choice(shapes)
            if sh == "circle": g = f'<circle cx="{lx}" cy="{ly}" r="9" fill="none" stroke="#E2E8F0" stroke-width="2"/>'
            elif sh == "tri": g = f'<path d="M{lx} {ly-10} L{lx+10} {ly+8} L{lx-10} {ly+8} Z" fill="none" stroke="#E2E8F0" stroke-width="2" stroke-linejoin="round"/>'
            elif sh == "hex": g = f'<path d="M{lx-6} {ly-10} h12 l6 10 -6 10 h-12 l-6 -10 z" fill="none" stroke="#E2E8F0" stroke-width="2"/>'
            elif sh == "sq": g = f'<rect x="{lx-8}" y="{ly-8}" width="16" height="16" fill="none" stroke="#E2E8F0" stroke-width="2"/>'
            else: g = f'<path d="M{lx-10} {ly-4} h20 M{lx-10} {ly+4} h14" stroke="#E2E8F0" stroke-width="2.4" stroke-linecap="round"/>'
            shelf += g
            if random.random() < .5:
                boxes.append((x - 3, y + 62 - ph - 3, pw + 6, ph + 6, f"brand {chr(65+random.randint(0,7))}", random.randint(94, 99) / 100))
            x += pw + 12
    bx = ""
    for i, (x, y, w, h, lab, cf) in enumerate(boxes[:9]):
        t = i * .45
        bx += (f'<g opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{t/9+0:.3f};{t/9+.06:.3f};.92;1" dur="9s" repeatCount="indefinite"/>'
               f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{CY}" stroke-width="1.8"/>'
               f'<rect x="{x}" y="{y-14}" width="{len(lab)*6+34}" height="14" fill="{CY}"/>'
               f'<text x="{x+4}" y="{y-3.5}" fill="{DEEP}" font-family="{FONT}" font-size="10" font-weight="700">{lab} {cf:.2f}</text></g>')
    cap = f'<text x="24" y="{H-12}" fill="{MUT}" font-family="{FONT}" font-size="11.5">Illustration: generic shapes stand in for brand logos &#183; not actual dataset images</text>'
    save("projects/logo-detection.svg", fig_frame(W, H, shelf + bx + cap, "Illustration of object detection boxes with confidence scores on a product shelf"))

def proj_forecast():
    W, H = 640, 330
    random.seed(3)
    n, split = 60, 44
    xs = [40 + i * (560 / (n - 1)) for i in range(n)]
    def val(i): return 190 - (i * .9) - 38 * math.sin(i / 52 * 2 * math.pi * 4.3) - 14 * math.sin(i * 1.1) + random.uniform(-6, 6)
    hist = [(xs[i], val(i)) for i in range(split)]
    fc = [(xs[i], val(i) * .6 + (190 - i * .9 - 38 * math.sin(i / 52 * 2 * math.pi * 4.3)) * .4) for i in range(split - 1, n)]
    d1 = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in hist)
    d2 = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in fc)
    up = "".join(f"{x:.1f},{y-14-(i*1.6):.1f} " for i, (x, y) in enumerate(fc))
    dn = "".join(f"{x:.1f},{y+14+(i*1.6):.1f} " for i, (x, y) in reversed(list(enumerate(fc))))
    grid = "".join(f'<line x1="40" x2="600" y1="{y}" y2="{y}" stroke="#1c2b40"/>' for y in (70, 120, 170, 220, 270))
    body = (grid + f'<line x1="40" x2="600" y1="285" y2="285" stroke="#35516b"/>'
            f'<rect x="{xs[split-1]:.0f}" y="48" width="{600-xs[split-1]:.0f}" height="237" fill="{CY}" opacity=".05"/>'
            f'<polygon points="{up}{dn}" fill="{CY}" opacity="0"><animate attributeName="opacity" values="0;0;.2;.2;0" keyTimes="0;.5;.7;.92;1" dur="8s" repeatCount="indefinite"/></polygon>'
            f'<path d="{d1}" fill="none" stroke="{TXT}" stroke-width="2.2" stroke-linejoin="round" pathLength="100" stroke-dasharray="100"><animate attributeName="stroke-dashoffset" values="100;0;0;0" keyTimes="0;.45;.92;1" dur="8s" repeatCount="indefinite"/></path>'
            f'<path d="{d2}" fill="none" stroke="{CY}" stroke-width="2.4" stroke-dasharray="6 5" pathLength="100" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.45;.5;.92;1" dur="8s" repeatCount="indefinite"/></path>'
            f'<text x="48" y="62" fill="{MUT}" font-family="{FONT}" font-size="12">history</text>'
            f'<text x="{xs[split-1]+10:.0f}" y="62" fill="{SKY}" font-family="{FONT}" font-size="12">forecast</text>'
            f'<text x="24" y="{H-12}" fill="{MUT}" font-family="{FONT}" font-size="11.5">Illustration: synthetic series, not thesis data</text>')
    save("projects/forecasting.svg", fig_frame(W, H, body, "Illustration of a time series with a forecast and confidence band"))

if __name__ == "__main__":
    wordmark(); network(); divider(); labs_card(); lab_buttons(); icons(); honours(); buttons()
    chips("toolkit.svg", [
        ("Programming & frameworks", ["Python", "PyTorch", "TensorFlow", "OpenCV", "SQL"]),
        ("Methods & evaluation", ["Cross-validation", "Feature engineering", "Balanced accuracy", "Error analysis", "Reproducible ML", "Experiment tracking", "Model monitoring & validation"])])
    proj_logo(); proj_forecast()
    print("svgs ok:", len(os.listdir(A)))
