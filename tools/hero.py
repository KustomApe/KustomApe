# /// script
# dependencies = ["fonttools"]
# ///
"""プロフィール README の hero（assets/hero-*.svg）を作る。

墨の筆あとをタコメーターに見立てた図。<img> の SVG は外のフォントを読めないので、
文字はすべて輪郭（path）にして埋め込む。色や文言を変えたら流し直す。

  uv run tools/hero.py <フォントのフォルダ>
  （archivo.ttf / jbm.ttf / yuji.ttf。どれも Google Fonts の OFL）
"""
import math, random, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

F = Path(sys.argv[1])
OUT = Path(__file__).resolve().parent.parent / "assets"
WIDE = inst(TTFont(F / "archivo.ttf"), {"wght": 900, "wdth": 125})
SANS = inst(TTFont(F / "archivo.ttf"), {"wght": 600, "wdth": 100})
MONO = inst(TTFont(F / "jbm.ttf"), {"wght": 500})
SUMI = TTFont(F / "yuji.ttf")
START, SWEEP, MAX = 225, 270, 9  # 0 の角度・振れ幅・目盛りの最大


def text(font, s, x, y, size, track=0, anchor="start"):
    gs, cmap, k = font.getGlyphSet(), font.getBestCmap(), size / font["head"].unitsPerEm
    names = [cmap[ord(c)] for c in s]
    width = sum(gs[n].width * k + track for n in names) - track
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for n in names:
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += gs[n].width * k + track
    return pen.getCommands()


def pt(cx, cy, r, v):
    a = math.radians(START - SWEEP * v / MAX)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def bristles(cx, cy, r, w, a, b, n, seed, ragged):
    """細い弧を重ねて筆あとにする。先へ行くほど毛がばらけて、かすれる。"""
    rnd, out = random.Random(seed), []
    for i in range(n):
        t = i / (n - 1)
        rr = r - w / 2 + w * t
        s = a + rnd.uniform(0, .12) + .14 * abs(t - .5)
        e = b - rnd.random() ** 1.6 * ragged
        x1, y1 = pt(cx, cy, rr, s)
        x2, y2 = pt(cx, cy, rr + rnd.uniform(-1.5, 1.5), e)
        big = int(SWEEP * (e - s) / MAX > 180)
        out.append(f'<path d="M{x1:.1f} {y1:.1f}A{rr:.1f} {rr:.1f} 0 {big} 1 {x2:.1f} {y2:.1f}" '
                   f'pathLength="1" stroke-width="{w / n * rnd.uniform(.8, 1.9):.1f}"/>')
    return "".join(out)


def gauge(cx, cy, r, ink, sub, red):
    ticks, nums = "", ""
    for i in range(MAX * 5 + 1):
        v, major = i / 5, i % 5 == 0
        (x1, y1), (x2, y2) = pt(cx, cy, r - 34, v), pt(cx, cy, r - (56 if major else 44), v)
        ticks += (f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{red if v >= 7.5 else ink}" '
                  f'stroke-width="{4 if major else 1.6}"/>')
        if major:
            x, y = pt(cx, cy, r - 80, v)
            nums += f'<path fill="{red if v >= 7.5 else ink}" d="{text(SANS, str(i // 5), x, y + 9, 26, 0, "middle")}"/>'
    # 針は 6.5 を指した形で描き、アニメーションはそこからの差で回す（動きを切った環境でも絵になる）
    nx, ny = pt(cx, cy, r - 40, 6.5)
    bx, by = pt(cx, cy, -34, 6.5)
    s = r * .2
    return f'''<g fill="none" stroke="{ink}" stroke-linecap="round" class="b">{bristles(cx, cy, r, 40, 0, 7.3, 26, 35, 1.7)}</g>
<g fill="none" stroke="{red}" stroke-linecap="round" class="b r">{bristles(cx, cy, r, 40, 7.5, 9.1, 24, 7, .5)}</g>
<g>{ticks}{nums}</g>
<path fill="{sub}" d="{text(MONO, "x1000 r/min", cx, cy + r * .43, 17, 0, "middle")}"/>
<rect x="{cx - s / 2:.1f}" y="{cy + r * .56:.1f}" width="{s:.1f}" height="{s:.1f}" rx="5" fill="{red}"/>
<path fill="#fff" d="{text(SUMI, "墨", cx, cy + r * .56 + s * .84, s * .88, 0, "middle")}"/>
<g class="n" style="transform-origin:{cx}px {cy}px"><path d="M{bx:.1f} {by:.1f}L{nx:.1f} {ny:.1f}" stroke="{red}" stroke-width="7" stroke-linecap="round"/></g>
<circle cx="{cx}" cy="{cy}" r="17" fill="{ink}"/>'''


CSS = '''@media (prefers-reduced-motion:no-preference){
.b path{stroke-dasharray:1 1.2;animation:d 1.5s cubic-bezier(.3,0,.2,1) both}
.r path{animation-delay:.9s;animation-duration:.5s}
.n{animation:s 2.2s cubic-bezier(.3,0,.2,1) both,i 3.2s 2.2s ease-in-out infinite}}
@keyframes d{from{stroke-dashoffset:1.1}to{stroke-dashoffset:0}}
@keyframes s{0%{transform:rotate(-195deg)}60%{transform:rotate(52deg)}100%{transform:rotate(0)}}
@keyframes i{0%,100%{transform:rotate(0)}40%{transform:rotate(-5deg)}55%{transform:rotate(3deg)}}'''


def build(name, w, h, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
           f'<title>ask35 — ReDesign the Made in Japan.</title><style>{CSS}</style>{body}</svg>')
    (OUT / f"{name}.svg").write_text(svg)
    print(name, len(svg) // 1024, "KB")


OUT.mkdir(exist_ok=True)
for theme, ink, sub, red in (("dark", "#f0ede6", "#9198a1", "#ff4b33"), ("light", "#14130f", "#59636e", "#d42a14")):
    p = lambda font, s, x, y, size, c=ink, t=0: f'<path fill="{c}" d="{text(font, s, x, y, size, t)}"/>'
    build(f"hero-{theme}", 1280, 480,
          p(WIDE, "ask35", 0, 262, 196, t=-6)
          + p(SANS, "ReDesign the Made in Japan.", 6, 338, 45)
          + p(MONO, "software / cars / ink", 6, 392, 25, sub)
          + gauge(1040, 252, 212, ink, sub, red))
    build(f"hero-{theme}-sm", 720, 800,
          p(WIDE, "ask35", 0, 170, 184, t=-6)
          + p(SANS, "ReDesign the Made in Japan.", 4, 252, 50)
          + gauge(360, 540, 222, ink, sub, red))
