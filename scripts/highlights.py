"""Writes the "Flowstate features" section into the homepage (index.html), as its fourth section.

Run:  python3 scripts/highlights.py
The features follow Flowstate's own side menu. Styles: public/assets/highlights.css.
"""
import pathlib
import re

PAGE = pathlib.Path(__file__).resolve().parent.parent / "index.html"
ART = "#4a5fe4 url(/img/home/art-tall.jpg) center/cover"


def at(x, y, w, inner, cls="c", extra=""):
    return f'<div class="{cls}" style="left:{x}cqw;top:{y}cqw;width:{w}cqw;{extra}">{inner}</div>'


def row(a, b, line=True):
    return f'<div class="r" style="padding:2.7cqw 0;{"border-top:1px solid #e6e2da" if line else ""}"><span>{a}</span>{b}</div>'


# Persona: a question, and the start of the answer
persona = at(9, 25, 82, '<div class="r"><span style="font-size:5.4cqw">What needs me today?</span><span style="width:9cqw;height:9cqw;border-radius:50%;background:#0021cc;display:grid;place-items:center;flex:none"><svg viewBox="0 0 20 20" width="50%"><path d="M10 16V4M5 9l5-5 5 5" fill="none" stroke="#fff" stroke-width="2"/></svg></span></div>', extra="border-radius:9cqw;padding:3.6cqw 3.6cqw 3.6cqw 6.4cqw") + at(
    9, 49, 82, '<p class="s">Three things, most urgent first</p><p style="margin-top:4cqw"><b style="font-weight:600">Mrs A.</b> isn’t checked in. It was due at 08:00.</p><p style="margin-top:3cqw"><b style="font-weight:600">Oakwood House</b> has an open shift at 14:00. Two carers fit.</p><p style="margin-top:3cqw"><b style="font-weight:600">Grace Owusu’s</b> DBS has expired.</p><p style="margin-top:3cqw">Shall I start with Mrs A.?</p>', extra="padding-bottom:12cqw")

# Packages: a stack of cards, one per place or person
packs = [("Mr D.", "Care at home", 22, 14, "#dfe4ff"), ("Riverside", "Hospice", 38, 10, "#c9d1ff"), ("Oakwood House", "Care home", 54, 6, "#fff")]
packages = "".join(at(x, y, 100 - 2 * x, f'<div class="r"><span class="s">{n}</span><span class="g">{t}</span></div>' + ('' if y < 54 else row("Team", '<span class="q">12 carers</span>') .replace("padding:2.7cqw", "margin-top:4cqw;padding:2.7cqw") + row("Shifts this week", '<span class="q">41</span>') + row("Paid by", '<span class="q">City council</span>')), extra=f"background:{bg};min-height:{52 if y == 54 else 30}cqw") for n, t, y, x, bg in packs)

# Shifts: four days of the rota, with one still open
bars = {0: [(4, 26), (36, 20), (64, 30)], 1: [(12, 34), (54, 18)], 2: [(4, 18), (28, 30), (66, 24)], 3: [(18, 28), (52, 40)]}
cells = "".join(f'<rect x="{9 + d * 21.5}" y="{30 + a * .92}" width="19" height="{h * .92 - 2}" rx="2.4" fill="{"#ff6a3d" if (d, a) == (2, 28) else "#ffffff" if (d + i) % 3 else "#8fa0ff"}"/>' for d, vs in bars.items() for i, (a, h) in enumerate(vs))
days = "".join(f'<text x="{9 + d * 21.5}" y="22" font-size="6.6" fill="#fff" font-family="var(--font-display)" font-weight="500">{n}</text>' for d, n in enumerate(("Mon", "Tue", "Wed", "Thu")))
shifts = f'<svg class="d" viewBox="0 0 100 125">{days}{cells}<text x="54.6" y="64" font-size="4.6" font-weight="600" fill="#3d1002" font-family="var(--font-body)">Open</text></svg>'

# Supply: one shift, asked of three agencies
supply = '<svg class="d" viewBox="0 0 100 125" fill="none" stroke="#0021cc" stroke-width=".7"><path d="M22 48v53M22 69h12M22 85h12M22 101h12" /></svg>' + at(
    8, 18, 84, '<p class="q">Cover needed</p><p class="s" style="margin-top:.6cqw">Oakwood House<br>Saturday, 08:00</p>') + "".join(
    at(33, y, 59, f'<div class="r"><span>{n}</span><span class="g {c}">{t}</span></div>', extra="padding:3.4cqw 4cqw;border-radius:3.4cqw") for y, n, t, c in ((63, "Agency 1", "Offered", "ok"), (79, "Agency 2", "Asked", ""), (95, "Agency 3", "Declined", "no")))

# Cases: four stages, drawn as a path
dots = "".join(f'<circle cx="17" cy="{y}" r="4.2" fill="{"#fff" if i < 2 else "#ff6a3d" if i == 2 else "none"}" stroke="{"#6f7fe0" if i == 3 else "none"}" stroke-width="1"/><text x="29" y="{y + 1}" font-size="7.4" font-weight="500" font-family="var(--font-display)" fill="{"#fff" if i < 3 else "#8f9bea"}">{n}</text><text x="29" y="{y + 7.6}" font-size="4.5" font-family="var(--font-body)" fill="#b7c0fa">{t}</text>' for i, (y, n, t) in enumerate(((24, "Reported", "08:17, by the coordinator"), (50, "Investigating", "The person is safe"), (76, "Action", "Cover the visit"), (102, "Resolved", "With the outcome recorded"))))
cases = f'<svg class="d" viewBox="0 0 100 125"><path d="M17 24v52" stroke="#fff" stroke-width="1"/><path d="M17 76v22" stroke="#6f7fe0" stroke-width="1" stroke-dasharray="1.5 2.5"/>{dots}</svg>'

# Workforce: a carer and their checks
workforce = at(8, 20, 84, '<div style="display:flex;gap:4cqw;align-items:center"><span style="width:16cqw;height:16cqw;border-radius:50%;background:#0021cc;color:#fff;display:grid;place-items:center;font:500 6cqw var(--font-display);flex:none">PN</span><div><p class="s">Priya Nair</p><p class="q">Care assistant</p></div></div><div style="margin-top:5cqw">' + row("Enhanced DBS", '<span class="g ok">In date</span>') + row("Right to work", '<span class="g ok">In date</span>') + row("First aid", '<span class="g wn">Due soon</span>') + row("Rest before shift", '<span class="g ok">Enough</span>') + "</div>", extra="padding-bottom:4cqw")

# Watchboard: visits started on time
hs = (52, 61, 48, 66, 70, 58, 74, 69, 63, 78, 72, 81)
watch = at(9, 34, 100, '<p class="q">Visits started on time</p><p style="font:500 21cqw/1 var(--font-display);letter-spacing:-.06em;margin-top:2cqw">86%</p>' + '<div style="display:flex;gap:1.7cqw;align-items:flex-end;height:44cqw;margin-top:5cqw">' + "".join(f'<i style="flex:1;border-radius:1cqw 1cqw 0 0;height:{h}%;background:{"#0021cc" if i == 9 else "#c9d1ff"}"></i>' for i, h in enumerate(hs)) + "</div>", extra="height:100cqw;border-radius:4.4cqw 0 0 0")

# Office: an invoice, made from the visits
office = at(16, 17, 74, "", extra="height:120cqw;background:#cdc4b3;transform:rotate(4deg);box-shadow:none") + at(12, 21, 76, '<p class="s">Invoice</p><p class="q" style="margin-top:.6cqw">City council, 1 to 28 December</p><div style="margin-top:7cqw">' + row("Hours commissioned", "<span>84</span>") + row("Hours delivered", "<span>82.5</span>") + row("Visits", "<span>110</span>") + '</div><div class="r" style="border-top:2px solid #1c1b19;margin-top:1cqw;padding-top:4cqw"><span>Total</span><span style="font:500 8.6cqw var(--font-display);letter-spacing:-.04em">£1,980</span></div>', extra="height:118cqw;border-radius:2cqw;padding:7cqw")

FEATURES = [
    ("Persona", ART, persona, "Where you work with Associate, your care partner. Ask what needs you, and it suggests what to do next. You confirm every change."),
    ("Packages", "#e4dccb", packages, "Every person, care home and hospice you support in one list, with the team that knows them and who pays."),
    ("Shifts", "#0021cc", shifts, "Plan the week with rotas, see what’s still open, and answer carers’ requests for shifts, swaps and time off."),
    ("Supply", "#cfd6ff", supply, "Ask the agencies on your own list to cover a shift. They reply with a worker or a no, and you choose."),
    ("Cases", "#00107a", cases, "Follow an incident from the first report to a recorded outcome, with every step and its owner."),
    ("Workforce", "#d9e6dc", workforce, "Bring carers in, keep their checks and training up to date, and see who is ready for each shift."),
    ("Watchboard", ART, watch, "Today at a glance: visits started, late or missed, shifts still open, and what the Qualifiers have flagged."),
    ("Office", "#efe6d6", office, "Hours for payroll, and invoices made from the visits you delivered, on each payer’s rates."),
]
items = "".join(f'<li><div class="hl-art" style="--bg:{bg}" aria-hidden="true"><div class="hl-in">{art}</div></div><h3>{n}</h3><p>{t}</p></li>' for n, bg, art, t in FEATURES)
SECTION = f'''<!-- FEATURES: written by scripts/highlights.py -->
<section id="features" class="hl"><div class="hl-wrap"><div class="hl-head"><div><h2>Save hours of manual coordination with predictive care intelligence.</h2><p>A care coordinator’s day in one place, with Persona working across all of it. In beta.</p></div><div class="hl-links"><a href="/flowstate/">Explore Flowstate</a><a href="/persona/">Meet Persona</a></div></div>
<ul class="hl-list" tabindex="0" aria-label="Flowstate features">{items}</ul><p class="hl-note">Names and figures in the pictures are examples.</p></div></section>
<!-- /FEATURES -->
'''
s = PAGE.read_text(encoding="utf-8")
s = re.sub(r"<!-- FEATURES:.*?<!-- /FEATURES -->\n", "", s, flags=re.S)
cut = s.index("<!-- NUMBERS:")
s = s[:cut] + SECTION + s[cut:]
if "highlights.css" not in s:
    s = s.replace('<link rel="stylesheet" href="/assets/home.css">', '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400&display=swap">\n<link rel="stylesheet" href="/assets/home.css">\n<link rel="stylesheet" href="/assets/highlights.css">')
PAGE.write_text(s, encoding="utf-8")
print("features written")
