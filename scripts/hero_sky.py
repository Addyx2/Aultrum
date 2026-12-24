"""Draws the sky in the homepage's opening: a V of geese, clouds, and the air streams that carry them.

Run:  python3 scripts/hero_sky.py && npm run -s build:home-css
Styles are in styles/home.css, under "The sky".
"""
import pathlib
import re

PAGE = pathlib.Path(__file__).resolve().parent.parent / "index.html"
BODY = "M-14-1.2Q-5-4.2 5-2.4 11-1.6 17-3.4 19.6-4 22.6-2.2 18-1.2 13 .4 5 4-5 2Z"
CLOUD = "M20 60a20 20 0 0 1 4-39.6A34 34 0 0 1 88 14a25 25 0 0 1 40 13 17 17 0 0 1 6 33Z"
STREAMS = ["M-1000 330C-700 250-190 402-40 344C150 270 290 408 470 322S760 150 1300 214 1750 200 1950 250", "M-1000 384C-700 300-190 432-40 384C170 316 310 442 500 362S800 214 1300 262 1750 250 1950 300", "M-1000 440C-700 360-190 478-40 424C120 366 250 470 430 408 536 372 606 300 552 270 508 252 486 304 530 314"]

# x to start from, y, size, seconds to cross, depth
clouds = "".join(f'<g class="cl {c}" style="--x:{x}px;--t:{t}s;--d:-{round((1300 - x) / 1700 * t, 1)}s"><path d="{CLOUD}" transform="translate(0 {y}) scale({z})"/></g>' for x, y, z, t, c in (
    (560, 40, 1.5, 90, "far"), (120, 84, .9, 120, "far"), (1080, 120, 1.1, 105, "far"), (250, 262, 1.9, 58, ""), (800, 300, 1.4, 66, "")))
streams = "".join(f'<path class="st" d="{d}"/><path class="st run" pathLength="100" style="--t:{t}s" d="{d}"/>' for d, t in zip(STREAMS, (12, 15, 11)))
geese = ""
for i in range(9):
    k, side = -(-i // 2), 1 if i % 2 else -1
    x, y, z = 505 - k * 56, 205 + side * k * (27 if side > 0 else 23), 1.65 - k * .09
    geese += f'<g transform="translate({x} {y}) scale({z:.2f}) rotate(-7)"><g class="wing back" style="--d:-{k * .16 + i % 2 * .05:.2f}s"><path d="M6-1.6Q7-11 1-19-1-8-3-1Z"/></g><path d="{BODY}"/><g class="wing" style="--d:-{k * .16 + i % 2 * .05:.2f}s"><path d="M5-1Q3-13-11-22-7-8-7 1Z"/></g></g>'
SKY = f'<!-- SKY: written by scripts/hero_sky.py --><div class="sky" aria-hidden="true"><svg width="1000" height="500" viewBox="0 0 1000 500" fill="none">{clouds}{streams}<g class="flock">{geese}</g></svg></div><!-- /SKY -->\n'

s = PAGE.read_text(encoding="utf-8")
s = re.sub(r'<div class="flight" aria-hidden="true"><div class="goose-flock">.*?</svg></div></div></div>', "", s, flags=re.S)
s = re.sub(r"<!-- SKY:.*?<!-- /SKY -->\n", "", s, flags=re.S)
mark = "<!-- Live Telemetry Matrix Bar -->"
assert s.count(mark) == 1
PAGE.write_text(s.replace(mark, SKY + mark), encoding="utf-8")
print("sky written")
