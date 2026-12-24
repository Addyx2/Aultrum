"""Builds the Index page (public/index/index.html), served at /index/.

Run:  python3 scripts/index_page.py && python3 scripts/site_header.py
The footer is taken from the Flowstate page. Styles: public/assets/index-page.css.
The plan amounts match Aultrum ID's price list and /flowstate/#pricing.
"""
import pathlib

SITE = pathlib.Path(__file__).resolve().parent.parent
flow = (SITE / "public/flowstate/index.html").read_text(encoding="utf-8")
FOOTER = flow[flow.index("<footer"):flow.index("</footer>") + 9]
DEMO = "/elements/book-a-demo/"

# ── The day ──────────────────────────────────────────────────────────────
ROWS = [
    ("Priya", "Nair", [(0, 1, "Mr D.", "done"), (3, .9, "Mrs K.", "off"), (4, 1.5, "Mr T.", "off")]),
    ("Daniel", "Reid", [(1, 1, '<span>Mrs A.</span><span class="long">Not checked in</span>', "miss"), (2.5, 1, "Mr B.", ""), (4, 1, "Mrs P.", "off")]),
    ("Sarah", "Mensah", [(.5, 1, "Mrs C.", "done"), (2, 1, "Mr W.", ""), (3.5, 1, "Mrs J.", "off")]),
    ("Mark", "Ellis", [(1, 1, "Mr H.", "done"), (3, 2, "Mrs L.", "off")]),
]
HOURS = "".join(f'<span class="{"late" if h > 9 else ""}">{h:02d}:00</span>' for h in range(7, 13))
DAY = "".join(
    f'<div class="row"><i>{a}&nbsp;<span>{b}</span></i><div class="lane">' + "".join(
        f'<div class="v {c}" style="--s:{s};--w:{w}">{t}</div>' for s, w, t, c in vs) + "</div></div>"
    for a, b, vs in ROWS)

# ── The story ────────────────────────────────────────────────────────────
STORY = [
    ("08:15", "Mrs A.’s visit hasn’t started.",
     "It was booked for 08:00. Fifteen minutes on, nobody has checked in, so it goes to the top of the coordinator’s day.",
     '''<div class="ui"><p class="t">Needs you today</p><ul class="rows" style="margin-top:12px">
<li><div><strong style="font-weight:600">Mrs A. · not checked in</strong><p class="m">08:00–09:00 · Daniel Reid</p></div><span class="fake">Chase it</span></li>
<li><div>Open shift, Oakwood House<p class="m">Today 14:00–20:00</p></div><span class="fake ghost">Find cover</span></li>
<li><div>Mrs C. · 12 min late<p class="m">07:30–08:30 · Sarah Mensah</p></div><span class="fake ghost">Look into it</span></li></ul></div>'''),
    ("08:17", "First, is she safe?",
     "Associate offers to open a case. For a missed visit, the first step is the person, not the rota.",
     '''<div class="ui"><p class="m">Case · Attendance</p><p class="t" style="margin-top:4px">Morning visit not checked in, Mrs A.</p><ul class="ticks" style="margin-top:14px">
<li class="y">Check the person is safe now (ring 999, or NHS 111 for urgent advice, if needed)</li><li class="y">Contact the carer to find out what happened</li><li>Cover the visit or rearrange it</li><li>Tell the person or their family, as agreed</li><li>Decide on follow-up with the carer</li></ul></div>'''),
    ("08:24", "Who can go instead?",
     "Associate looks at who is free, whose checks are in date and who Mrs A. already knows, and says why. You confirm before anything is booked.",
     '''<div class="ui"><ul class="rows"><li><div><strong style="font-weight:600">Priya Nair</strong><p class="m">Strong rapport here</p></div><span class="tag ok">Excellent</span></li>
<li><div>Helen Moss<p class="m">First time at this Package</p></div><span class="tag ok">Good</span></li><li><div>Grace Owusu<p class="m">Enhanced DBS expired</p></div><span class="tag bad">Blocked</span></li></ul>
<div class="prop"><p style="font-size:14px;font-weight:600;color:#2f4a63">Proposed change</p><p style="margin:4px 0 14px">Book Priya Nair on 08:45–09:45 at Mrs A.</p><span class="fake">Confirm</span> <span class="fake ghost">Decline</span></div></div>'''),
    ("08:45", "Priya is at the door.",
     "The visit is on her phone with the time, the address and how to get in. When she clocks in, you see it.",
     '''<div class="phone"><div><h4>Hello, Priya</h4><p style="color:#64748b;font-size:15px">Thursday 24 December</p><div class="job"><span class="tag" style="background:#eeebff;color:#4a37cf">Next shift</span><h4 style="margin-top:12px">Mrs A.</h4><p style="color:#475569">Home visit · Care assistant</p>
<p style="background:#f8fafc;border-radius:12px;padding:12px;margin-top:14px;font-variant-numeric:tabular-nums">Today, 08:45–09:45</p><p style="background:#fffbeb;color:#854d0e;border-radius:12px;padding:12px;margin-top:8px;font-size:15px">Key safe by the front door</p><div class="go">Clock in</div></div></div></div>'''),
    ("09:50", "Closed, with a record of who did what.",
     "Each step has a name and a time beside it. Care notes stay in your care-records system.",
     '''<div class="ui"><p class="t">Morning visit not checked in, Mrs A.</p><ol class="stages"><li>Reported</li><li>Investigating</li><li>Action</li><li><strong style="font-weight:600">Resolved</strong></li></ol><ul class="rows">
<li><span>Case opened</span><span class="m">Tom Bright, 08:17</span></li><li><span>Mrs A. is safe</span><span class="m">Tom Bright, 08:19</span></li><li><span>Priya Nair booked</span><span class="m">Tom Bright, 08:26</span></li><li><span>Family told, as agreed</span><span class="m">Tom Bright, 08:31</span></li><li><span>Resolved</span><span class="m">Tom Bright, 09:50</span></li></ul></div>'''),
]
TRACK = "".join(
    f'<div class="step" style="grid-row:{i}"><time>{t}</time><h3>{h}</h3><p>{p}</p></div><div class="shot">{s}</div>'
    for i, (t, h, p, s) in enumerate(STORY, 1))

# ── The layers: five plates drawn in isometric, with one visit running through ──
OX, GAP, UX, UY = 360, 112, 26, 13  # a plate is 12 × 12 units


def pt(x, y, lift):
    return OX + (x - y) * UX, 640 - lift + (x + y) * UY - 156


def quad(x, y, w, h, lift, fill, extra=""):
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in (pt(x, y, lift), pt(x + w, y, lift), pt(x + w, y + h, lift), pt(x, y + h, lift)))
    return f'<polygon points="{p}" fill="{fill}" {extra}/>'


def plate(n, top, side, art):
    lift, t = n * GAP, 11
    l, b, r = pt(0, 12, lift), pt(12, 12, lift), pt(12, 0, lift)
    edge = f'<path d="M{l[0]} {l[1]}L{b[0]} {b[1]}L{r[0]} {r[1]}v{t}L{b[0]} {b[1]+t}L{l[0]} {l[1]+t}z" fill="{side}"/>'
    return f'<g class="plate p{n}" style="--shut:{n * GAP - n * 16}px">{edge}{quad(0, 0, 12, 12, lift, top)}{art(lift)}{quad(9.1, 9.1, 1.9, 1.9, lift, "#ff6a3d")}</g>'


def visits(l):
    out = ""  # leaves the front corner clear for the visit being followed
    for y, spans in enumerate([[(.8, 2.6), (4.4, 2), (7.4, 3.6)], [(1.6, 2), (4.6, 3), (8.6, 2.4)], [(.8, 3.6), (8.2, 2.6)], [(2, 2.4), (5.4, 2.6), (9, 2)], [(.8, 2), (3.8, 4.4)]]):
        out += "".join(quad(x, .8 + y * 2.2, w, 1.6, l, "#b9c3ff") for x, w in spans)
    return out


def flags(l):
    c = ["#2f9e6b", "#2f9e6b", "#e2a33a", "#2f9e6b", "#2f9e6b"]
    return "".join(quad(1.2 + x * 2, 1.2 + y * 2, 1.1, 1.1, l, c[(x * 2 + y) % 5]) for x in range(5) for y in range(5) if not (x == 4 and y == 4))


def stages(l):
    return "".join(quad(1 + i * 2.6, 1.2, 2.2, .7, l, "#0021cc" if i < 3 else "#c3cbf7") for i in range(4)) + "".join(
        quad(1, 3 + i * 1.7, .9, .9, l, "#0021cc") + quad(2.4, 3.15 + i * 1.7, w, .6, l, "#c3cbf7") for i, w in enumerate((2.4, 2, 5.6, 7, 4.4)))


def spark(l):
    (x, y) = pt(10.05, 10.05, l)
    c = quad(0, 0, 12, 12, l, "#fff")
    return f'<clipPath id="cp">{c}</clipPath><g clip-path="url(#cp)" fill="none" stroke="#8fa0ff" stroke-width="2">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r / 2}"/>' for r in (68, 112, 160, 212, 268)) + "</g>"


def confirm(l):
    return quad(1.2, 8.8, 3.6, 2.2, l, "#0021cc") + quad(5.3, 8.8, 3.2, 2.2, l, "#d9dcec") + quad(1.4, 1.6, 7, .7, l, "#c3cbf7") + quad(1.4, 3, 4.6, .7, l, "#c3cbf7")


a, b = pt(10.05, 10.05, 0), pt(10.05, 10.05, 4 * GAP)
SVG = (f'<svg viewBox="38 28 644 790" role="img" aria-label="Five layers of Flowstate, one above the other, with the same visit marked on each">'
       + plate(0, "#dfe4ff", "#8d9bf0", visits) + plate(1, "#fff9ed", "#c9c0ad", flags) + plate(2, "#ffffff", "#bcc4ea", stages)
       + plate(3, "#00107a", "#000948", spark) + plate(4, "#fff9ed", "#c9c0ad", confirm)
       + f'<line class="thread" x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#ff6a3d" stroke-width="2.5" stroke-dasharray="3 7" stroke-linecap="round"/></svg>')
LAYERS = [
    (4, "You", "Associate doesn’t book, move or close anything until you confirm it."),
    (3, "Associate", "Your care partner. It reads the layers below and suggests what to do next."),
    (2, "Cases", "What happened, what’s left to do, and who is doing it."),
    (1, "Qualifiers", "Checks, training, rest and rapport, looked at before a shift starts."),
    (0, "Packages, carers and shifts", "Who needs a visit, who can go, and when."),
]
STACK = "".join(f'<li data-p="{n}"><h3>{h}</h3><p>{p}</p></li>' for n, h, p in LAYERS)

PLANS = [("Starter", "£129", "25 active carers and 2,000 Persona Credits every month."),
         ("Growth", "£449", "100 active carers and 7,500 Persona Credits every month."),
         ("Enterprise", "Let’s talk", "For larger and multi-branch organisations. Carers and credits to suit you.")]
PRICES = "".join(f'<li><h3>{n}</h3><p>{t}</p><span class="amt">{a}</span></li>' for n, a, t in PLANS)

PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Get every visit covered | Flowstate by Aultrum</title>
<meta name="description" content="Flowstate shows care coordinators the visits that are late or missed, and helps them decide what to do next. In beta.">
<meta name="robots" content="noindex">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&family=Space+Grotesk:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Newsreader:opsz,wght@6..72,400&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,400,0,0&display=block">
<link rel="stylesheet" href="/assets/home.css">
<link rel="stylesheet" href="/assets/index-page.css">
<script>document.documentElement.classList.add("js")</script>
<script src="/assets/index-page.js" defer></script>
</head>
<body class="bg-surface font-body-md text-body-md text-on-surface antialiased">
<header></header><main class="ix pt-16">
<section class="open"><div class="wrap"><h1>Get every visit covered.</h1>
<div class="open-row"><p class="lead">Flowstate shows you when a visit is late or missed. Associate, your care partner, works out what you could do next. You decide.</p>
<div><div class="open-act"><a class="btn" href="{DEMO}">Book a demo</a><a class="link" href="#story">See a missed visit handled</a></div><p class="beta">For care coordinators. In beta.</p></div></div></div>
<div class="day"><div class="wrap"><div class="day-card" role="img" aria-label="Example rota at 08:15. Four carers have visits this morning. Daniel Reid’s 08:00 visit to Mrs A. is not checked in.">
<div class="day-top"><b>Today’s visits</b><span><span class="long">Northfield Home Care, </span>example data</span></div>
<div class="day-grid"><div class="hours">{HOURS}</div>{DAY}<div class="now" style="--at:.2083"></div></div></div></div></div></section>
<section class="story" id="story" style="scroll-margin-top:0"><div class="wrap"><div class="story-head"><h2>One missed visit, start to finish.</h2><p class="lead">The same visit from the rota above, on an ordinary Thursday morning.</p></div><div class="track">{TRACK}</div></div></section>
<section class="layers"><div class="wrap"><h2>How it fits together</h2><p class="lead">Follow Mrs A.’s visit up through Flowstate. Each layer adds what the one below doesn’t know.</p>
<div class="stack">{SVG}<ul>{STACK}</ul></div></div></section>
<section class="close wrap">
<div class="pair" id="cases"><div><h2>Every kind of case has a first step ready.</h2><p class="lead">Pick what happened and Flowstate lays out the steps. Clinical details stay in your care-records system.</p></div>
<div class="shot"><div class="ui"><p class="t">What happened?</p><ul class="rows" style="margin-top:10px"><li><div>Attendance<p class="m">A missed, late or short visit</p></div></li><li><div>Safeguarding<p class="m">A concern that someone may be at risk of harm</p></div></li><li><div>Complaint<p class="m">From a person, a family or a commissioner</p></div></li><li><div>Access or property<p class="m">Key safe, keys, the home or belongings</p></div></li></ul></div></div></div>
<div class="pair flip" id="qualifiers"><div><h2>See the problem while it’s still next week’s.</h2><p class="lead">Qualifiers look at each coming shift and tell you what to fix or check, and why.</p></div>
<div class="shot"><div class="ui"><p class="t">Coming shifts</p><ul class="rows" style="margin-top:10px"><li><div>Grace Owusu<p class="m">Enhanced DBS expired, booked Friday</p></div><span class="tag bad">Compliance</span></li><li><div>Joy Adeleke<p class="m">Moving and handling training missing</p></div><span class="tag bad">Competence</span></li><li><div>Daniel Reid<p class="m">Late to 2 in 5 recent visits</p></div><span class="tag warn">Shift readiness</span></li><li><div>Mrs C.<p class="m">Six different carers in two weeks</p></div><span class="tag warn">Rapport</span></li></ul></div></div></div>
<div class="pair" id="carer-app"><div><h2>Carers get one clear screen.</h2><p class="lead">Where to be, when, and how to get in. They join your organisation from a link you send.</p></div>
<div class="shot low"><div class="crop"><img src="/img/home/carer-app.jpg" width="780" height="1080" loading="lazy" alt="The Carer App on a phone: Priya’s next shift with the time, address, key safe note and a Clock in button"></div></div></div>
</section>
<section class="price" id="pricing"><div class="wrap"><h2>Pay for the carers who worked.</h2><ul class="plans">{PRICES}</ul>
<div class="terms"><p>Prices are a month, plus VAT. Each active carer beyond your plan is £4 a month, billed as an Increased Allowance.</p><a class="link" href="/flowstate/#pricing">Pricing in full</a></div></div></section>
<section class="end"><div class="wrap"><h2>See it on a day like yours.</h2><a class="btn light" href="{DEMO}">Book a demo</a></div></section>
</main>{FOOTER}
</body>
</html>
'''
out = SITE / "public/index/index.html"
out.write_text(PAGE, encoding="utf-8")
print("wrote", out.relative_to(SITE))
