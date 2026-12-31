"""Writes aultrum.co.uk/elements/ and /elements/book-a-demo/ in the homepage's design.

Elements is the add-ons (Gateway, Peak, custom ones). Gateway and Peak are parked, so the page says they come later (December 2026). Their app is Canvas, at canvas.aultrum.co.uk. /canvas/ redirects here.
Header and footer come from the homepage (index.html). CSS: npm run build:home-css.
"""
import re
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
ROOT = SITE / "public" / "elements"
CONSOLE = "https://canvas.aultrum.co.uk"
DEMO = "/elements/book-a-demo/"
LOGIN = f"{CONSOLE}/login"
CONTACT = "Wisdom@aultrum.co.uk"

from site_home import home
head = home[: home.index("<header")].replace('<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">\n', '<link rel="icon" href="/brand/icon.svg" type="image/svg+xml">\n')
header = (SITE / "scripts" / "product_header.html").read_text(encoding="utf-8").strip()
footer = home[home.index("<footer") : home.index("</footer>") + 9]

NAV = [("Add-ons", "/elements/#modules", "modules"), ("See Gateway", "/elements/#try", "try"), ("How it will work", "/elements/#how", "how"), ("Custom builds", "/elements/#custom", "custom"), ("Flowstate", "/flowstate/", "flowstate"), ("Pleasant", "/pleasant/", "pleasant")]


LOCKUP = '<span class="brand-logo h-5 sm:h-6" aria-hidden="true"></span><span class="w-px h-5 bg-border-editorial" aria-hidden="true"></span><span class="font-headline-sm text-[17px] sm:text-[19px] leading-none tracking-tight text-ink-dark">Elements</span>'


def page_head(title, description):
    h = re.sub(r"<title>[^<]*</title>", f"<title>{title}</title>", head)
    return re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{description}">\n<meta property="og:image" content="https://aultrum.co.uk/elements/img/dashboard.jpg">', h)


def page_header(active):
    """Homepage header with the Aultrum logo and Elements, the Elements menu, and sign up and log in to the console."""
    h = header.replace('<span class="brand-logo h-5 sm:h-6" aria-hidden="true"></span>', LOCKUP, 1).replace('aria-label="Aultrum home"', 'aria-label="Aultrum Elements home"', 1)
    h = h.replace('data-path="ecosystem" href="/"', 'data-path="ecosystem" href="/elements/"', 1)
    nav = re.search(r'<nav class="hidden lg:flex[^"]*"[^>]*>.*?</nav>', h, re.S).group(0)

    def item(t, href, key):
        if key == active:
            return f'<a class="font-body-sm text-body-sm text-ink-primary" aria-current="page" href="{href}">{t}</a>'
        return f'<a class="font-body-sm text-body-sm text-on-surface-variant hover:text-ink-primary transition-colors" href="{href}">{t}</a>'

    h = h.replace(nav, re.sub(r">.*</nav>", ">" + "".join(item(*n) for n in NAV) + "</nav>", nav, flags=re.S))
    h = h.replace('data-path="book-a-demo" href="/elements/book-a-demo/"><span class="">Book a demo</span><span class="material-symbols-outlined text-[16px]">arrow_forward</span></a><a class="w-8', f'data-path="book-a-demo" href="{DEMO}"><span class="">Book a demo</span><span class="material-symbols-outlined text-[16px]">arrow_forward</span></a><a class="w-8')
    assert LOGIN in h
    return h


def write(path, title, description, active, main, extra=""):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page_head(title, description) + page_header(active) + main + footer + extra + "\n</body>\n</html>\n", encoding="utf-8")
    print("wrote", path)


W = "max-w-[1320px] mx-auto px-margin md:px-margin-md lg:px-margin-lg"
BAND, CTA = "#001da6", "#0021cc"
PILL_TEXT, DOT, SOFT = "#a5c4ff", "#528eff", "#b8d2ff"
H1 = "font-display-hero text-headline-lg md:text-display-hero text-ink-primary tracking-tight"
H2 = "font-headline-lg text-headline-md md:text-headline-lg text-ink-dark tracking-tight"
H2_WHITE = "font-headline-lg text-headline-md md:text-headline-lg text-white tracking-tight"
BTN = "inline-flex items-center justify-center gap-1.5 bg-ink-primary text-on-primary font-body-sm px-5 py-3 rounded-full hover:bg-primary-container transition-all"
ARROW = '<span class="material-symbols-outlined text-[18px]" aria-hidden="true">arrow_forward</span>'
GRID = '<div class="absolute inset-0 z-0 overflow-hidden pointer-events-none"><div class="absolute inset-0 opacity-15" style="background-image: linear-gradient(to right, #ffffff 1px, transparent 1px), linear-gradient(to bottom, #ffffff 1px, transparent 1px); background-size: 32px 32px;"></div></div>'
SHADOW = "shadow-[0_28px_70px_-24px_rgba(0,16,90,0.55)]"


def eyebrow(t):
    return f'<div class="font-label-mono text-label-mono text-ink-primary uppercase tracking-wider mb-2">{t}</div>'


def chip(t):
    return f'<span class="px-2.5 py-1 bg-surface rounded-full text-ink-secondary font-label-mono text-label-mono border border-border-editorial">{t}</span>'


def pill(t):
    return f'<div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-white/10 backdrop-blur-md border border-white/20 text-[{PILL_TEXT}] font-label-mono text-label-mono uppercase tracking-wider mb-3"><span class="w-1.5 h-1.5 rounded-full bg-[{DOT}] animate-pulse"></span>{t}</div>'


def frame(src, alt, w=2880, h=1800, base="/elements/img"):
    return f'<figure class="min-w-0 bg-surface-container-low border border-border-editorial rounded-xl p-2 shadow-sm"><img class="w-full h-auto rounded-lg border border-border-editorial" src="{base}/{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></figure>'


def check_list(items, dark=False):
    line, icon, text = ("border-white/15", "text-[#b8d2ff]", "text-white/90") if dark else ("border-border-editorial", "text-ink-primary", "text-ink-dark")
    return '<ul class="w-full">' + "".join(f'<li class="flex gap-3 py-3 border-t {line}"><span class="material-symbols-outlined text-[18px] {icon} shrink-0" aria-hidden="true">check</span><span class="font-body-md {text}">{i}</span></li>' for i in items) + "</ul>"


def cell(icon, label, title, text):
    lab = f'<span class="font-label-mono text-label-mono text-ink-primary uppercase tracking-wider">{label}</span>' if label else ""
    return f'<div class="bg-surface-container-lowest p-6 md:p-8 flex flex-col gap-3"><span class="material-symbols-outlined text-[22px] text-ink-primary" aria-hidden="true">{icon}</span>{lab}<h3 class="font-headline-sm text-headline-sm text-ink-dark">{title}</h3><p class="font-body-md text-ink-muted">{text}</p></div>'


def module(id, icon, name, text, chips, points):
    return f'''<article id="{id}" class="scroll-mt-24 bg-surface-container-low rounded-xl p-8 flex flex-col border border-border-editorial shadow-sm min-w-0">
<div class="flex items-center justify-between mb-6"><div class="flex items-center gap-3"><span class="w-10 h-10 rounded-full bg-ink-primary text-on-primary flex items-center justify-center shrink-0"><span class="material-symbols-outlined text-[20px]" aria-hidden="true">{icon}</span></span><h3 class="font-headline-md text-headline-sm md:text-headline-md text-ink-dark">{name}</h3></div><span class="px-2.5 py-1 rounded-full bg-ink-primary/10 text-ink-primary font-label-mono text-[10px] tracking-wider font-medium uppercase">COMING LATER</span></div>
<p class="font-body-md text-ink-muted mb-6">{text}</p>
<div class="flex flex-wrap gap-2 mb-6">{"".join(chip(c) for c in chips)}</div>
{check_list(points)}
<a class="mt-8 inline-flex items-center gap-2 font-body-sm font-medium text-ink-primary hover:translate-x-1 transition-transform" href="mailto:{CONTACT}?subject={name}"><span>Ask to hear when {name} is ready</span>{ARROW}</a>
</article>'''


def feature(id, label, title, body, items, image, flip=False):
    text = f'<div class="lg:col-span-5 flex flex-col items-start gap-4 min-w-0">{eyebrow(label)}<h2 class="{H2}">{title}</h2><p class="font-body-lg text-body-lg text-ink-muted">{body}</p>{check_list(items)}</div>'
    pic = f'<div class="lg:col-span-7 min-w-0 {"lg:order-first" if flip else ""}">{image}</div>'
    return f'<section id="{id}" class="w-full scroll-mt-20 border-t border-border-editorial"><div class="{W} py-16 md:py-24 grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-12 items-center">{text}{pic}</div></section>'


def cta_band(title, text, second, primary=None):
    return f'''<section class="w-full relative overflow-hidden bg-[{CTA}] py-20 md:py-28 text-center flex flex-col items-center">{GRID}<div class="relative z-10 {W} flex flex-col items-center">{pill("COMING LATER")}<h2 class="font-display-hero text-headline-lg md:text-display-hero text-white tracking-tight max-w-3xl">{title}</h2><p class="font-body-lg text-white/80 max-w-xl mt-4 mb-8">{text}</p><div class="flex flex-col sm:flex-row items-center gap-4"><a class="inline-flex items-center gap-2 bg-white text-ink-primary font-body-sm font-medium px-8 py-3.5 rounded-full hover:bg-white/90 transition-all shadow-md" href="{primary[0] if primary else DEMO}"><span>{primary[1] if primary else "Book a demo"}</span>{ARROW}</a>{second}</div></div></section>'''


def main_wrap(inner):
    return f'<main class="w-full pt-16 bg-surface"><div class="flex flex-col w-full text-on-surface">{inner}</div></main>'


# ---------------------------------------------------------------- Overview
STEPS = [
    ("key", "01", "Sign in", "Use the same Aultrum ID as Flowstate and Pleasant."),
    ("toggle_on", "02", "Switch on what you need", "Add Gateway or Peak for the services you run."),
    ("cable", "03", "Connect your systems", "Work with an add-on inside Flowstate, Pleasant or your own software."),
    ("monitoring", "04", "Look back", "See each conversation and event in one place, with what was sent and when."),
]
art_panel = f'''<figure class="relative overflow-hidden rounded-xl aspect-[4/3] md:aspect-[16/9] bg-[#2a46e0] bg-cover bg-center" style="background-image:url(/img/home/art-wide.jpg)"><img class="absolute left-[6%] top-[10%] w-[112%] max-w-none h-auto rounded-lg ring-1 ring-black/10 {SHADOW}" src="/elements/img/dashboard.jpg" alt="An early look at the Elements app: Gateway and Peak, connected systems and recent events" width="2880" height="1800" loading="lazy"><figcaption class="absolute bottom-3 left-3 px-3 py-1.5 rounded-full bg-surface/90 backdrop-blur-md font-body-sm text-body-sm text-ink-dark">The Elements app, an early look</figcaption></figure>'''


# ---------------------------------------------------------------- Demo
# A scripted walk-through of what Gateway does, so it needs no AI or phone line to show.
SCENARIOS = [
    ("enquiry", "A family looking for care", "Phone call · 7:45pm", [
        ("them", "Caller", "Hello, I'm looking for some help at home for my dad in Clifton."),
        ("gw", None, "Of course. Could I take your name and the best number to reach you on?"),
        ("them", "Priya", "Priya Shah, this number's fine. Ideally three mornings a week."),
        ("gw", None, "Thanks, Priya. I've passed your enquiry to the team and they'll call you back. Is there anything else I can help with?"),
    ], ("warning", "phone_in_talk", "New enquiry: Priya Shah", "Home care for her father · three mornings a week, Clifton · via Gateway", "Call back")),
    ("message", "A message for the team", "SMS · 6:12am", [
        ("them", "Grace", "Morning, it's Grace. I can't do my 8am at Meadow View today."),
        ("gw", None, "Thanks for telling us, Grace. I've passed your message to the team and someone will get back to you."),
    ], ("warning", "sms", "Message from Grace Miller", "Can’t do the 8am at Meadow View · via Gateway", "Call back")),
    ("urgent", "Someone in danger", "Web chat · 2:05am", [
        ("them", "Visitor", "My mum has fallen and she's on the floor."),
        ("gw", None, "If anyone is in danger or needs urgent medical help, call 999 now. I'm getting a member of our team to you straight away."),
    ], ("critical", "support_agent", "Urgent: a web chat visitor needs a person", "Possible emergency · the on-call person is alerted · via Gateway", "Open Gateway")),
]


def scenario_panel(key, title, channel, lines, card, first):
    msgs = "".join(
        f'<div data-line class="flex {"justify-start" if who == "them" else "justify-end"}"><div class="max-w-[85%] rounded-2xl px-3.5 py-2 font-body-md {"bg-surface-container-high text-ink-dark" if who == "them" else "bg-ink-primary text-on-primary"}"><p class="font-label-mono text-[10px] uppercase tracking-wider opacity-70 mb-0.5">{name or "Gateway"}</p><p>{text}</p></div></div>'
        for who, name, text in lines
    )
    sev, icon, ctitle, cdetail, fix = card
    crit = sev == "critical"
    result = f"""<div data-result class="rounded-xl border {"border-red-200 bg-red-50" if crit else "border-amber-200 bg-amber-50"} p-4 flex flex-col sm:flex-row sm:items-center gap-3 justify-between">
<div class="flex items-start gap-3 min-w-0"><span class="material-symbols-outlined text-[20px] {"text-red-600" if crit else "text-amber-600"}" aria-hidden="true">{icon}</span><div class="min-w-0"><p class="font-body-md text-ink-dark font-medium">{ctitle} <span class="ml-1 align-middle font-label-mono text-[10px] px-1.5 py-0.5 rounded {"bg-red-100 text-red-700" if crit else "bg-amber-100 text-amber-800"}">{"CRITICAL" if crit else "REVIEW"}</span></p><p class="font-body-sm text-body-sm text-ink-muted">{cdetail}</p></div></div>
<span class="shrink-0 inline-flex items-center rounded-lg px-3 py-1.5 font-body-sm text-white {"bg-red-600" if crit else "bg-ink-dark"}">{fix} →</span></div>"""
    return f"""<div data-scenario="{key}" role="tabpanel" aria-label="{title}" {"" if first else "hidden"} class="grid grid-cols-1 lg:grid-cols-2 gap-6">
<div class="bg-surface-container-lowest border border-border-editorial rounded-xl flex flex-col min-h-[340px]"><div class="px-4 py-3 border-b border-border-editorial flex items-center justify-between gap-2"><span class="font-body-sm text-body-sm text-ink-dark font-medium">{title}</span><span class="font-label-mono text-label-mono text-ink-muted">{channel}</span></div>
<div class="flex-1 p-4 space-y-3" data-thread aria-live="polite">{msgs}<div data-typing hidden class="flex justify-end"><span class="rounded-2xl bg-surface-container-high px-3.5 py-2 font-body-sm text-ink-muted">Gateway is typing…</span></div></div></div>
<div class="flex flex-col gap-4"><p class="font-label-mono text-label-mono text-ink-primary uppercase tracking-wider">What your team will see</p>{result}
<p class="font-body-sm text-body-sm text-ink-muted" data-note>Your team can read the conversation, take over and reply. Nothing is booked or changed until a person does it. Gateway isn’t an emergency service.</p></div>
</div>"""


TABS = "".join(
    f'<button type="button" role="tab" data-tab="{k}" aria-selected="{"true" if i == 0 else "false"}" class="px-4 py-2 rounded-full border font-body-sm text-body-sm transition-colors {"bg-ink-primary text-on-primary border-ink-primary" if i == 0 else "bg-surface text-ink-dark border-border-editorial hover:border-ink-primary"}">{t}</button>'
    for i, (k, t, *_rest) in enumerate(SCENARIOS)
)
TRY = f"""<section id="try" class="w-full scroll-mt-20 border-t border-border-editorial"><div class="{W} py-16 md:py-24">
<div class="max-w-2xl mb-8">{eyebrow("GATEWAY, STEP BY STEP")}<h2 class="{H2}">See how Gateway will handle a call.</h2><p class="font-body-lg text-ink-muted mt-3">Pick a situation. This is a scripted example with made-up people. Gateway takes enquiries and messages. It never books or changes anything itself.</p></div>
<div class="flex flex-wrap items-center gap-2 mb-6" role="tablist" aria-label="Situations">{TABS}<button type="button" data-replay class="ml-auto inline-flex items-center gap-1 font-body-sm text-body-sm text-ink-primary hover:text-ink-dark"><span class="material-symbols-outlined text-[18px]" aria-hidden="true">replay</span>Play again</button></div>
{"".join(scenario_panel(k, t, ch, lines, card, i == 0) for i, (k, t, ch, lines, card) in enumerate(SCENARIOS))}
</div></section>"""

TRY_JS = """<script>(()=>{const tabs=[...document.querySelectorAll("[data-tab]")],panels=[...document.querySelectorAll("[data-scenario]")];
const reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;let timers=[];const ON=["bg-ink-primary","text-on-primary","border-ink-primary"],OFF=["bg-surface","text-ink-dark","border-border-editorial"];
function play(p){timers.forEach(clearTimeout);timers=[];const lines=[...p.querySelectorAll("[data-line]")],typing=p.querySelector("[data-typing]"),result=p.querySelector("[data-result]"),note=p.querySelector("[data-note]");
if(reduce){lines.forEach(l=>l.hidden=false);typing.hidden=true;result.hidden=false;note.hidden=false;return}
lines.forEach(l=>l.hidden=true);result.hidden=true;note.hidden=true;typing.hidden=true;let t=300;
lines.forEach((l,i)=>{const gw=l.classList.contains("justify-end");if(gw){timers.push(setTimeout(()=>{typing.hidden=false;l.before(typing)},t));t+=1100}
timers.push(setTimeout(()=>{typing.hidden=true;l.hidden=false},t));t+=gw?700:900});
timers.push(setTimeout(()=>{result.hidden=false;note.hidden=false},t+300))}
function show(key){tabs.forEach(b=>{const on=b.dataset.tab===key;b.setAttribute("aria-selected",String(on));ON.forEach(c=>b.classList.toggle(c,on));OFF.forEach(c=>b.classList.toggle(c,!on))});
panels.forEach(p=>p.hidden=p.dataset.scenario!==key);play(panels.find(p=>p.dataset.scenario===key))}
tabs.forEach(b=>b.addEventListener("click",()=>show(b.dataset.tab)));document.querySelector("[data-replay]").addEventListener("click",()=>show(tabs.find(b=>b.getAttribute("aria-selected")==="true").dataset.tab));
const section=document.getElementById("try");let started=false;const start=()=>{if(!started){started=true;show(tabs[0].dataset.tab)}};
if("IntersectionObserver"in window){new IntersectionObserver((e,o)=>{if(e.some(x=>x.isIntersecting)){start();o.disconnect()}},{threshold:.3}).observe(section)}else start();})();</script>"""


overview = main_wrap(f'''
<section class="w-full pt-10 pb-16 md:pt-16 md:pb-24 {W}">
<div class="max-w-4xl flex flex-col items-start gap-space-md mb-12">
<h1 class="{H1}">Add-ons for the parts of care that need a hand.</h1>
<p class="font-body-lg text-body-lg text-on-surface-variant max-w-2xl mt-1">Elements add-ons will work alongside Flowstate and Pleasant. Gateway will answer enquiries at any hour. Peak will reward the people who deliver care. Neither is available yet.</p>
<div class="w-full max-w-xl mt-4 flex flex-col sm:flex-row items-stretch sm:items-center gap-3"><a class="{BTN}" href="/flowstate/"><span>See Flowstate, in beta</span><span class="material-symbols-outlined text-[16px]" aria-hidden="true">arrow_forward</span></a><a class="inline-flex items-center justify-center font-body-sm text-ink-primary hover:text-ink-dark px-4 py-3 rounded-full transition-colors font-medium" href="{DEMO}">Book a demo</a></div>
</div>
{art_panel}
</section>
<section id="modules" class="w-full scroll-mt-20 py-16 md:py-24 {W}">
<div class="max-w-2xl mb-12">{eyebrow("ADD-ONS")}<h2 class="{H2}">Two add-ons, coming later.</h2><p class="font-body-lg text-ink-muted mt-3">We’re finishing Flowstate first. When Gateway and Peak are ready, you’ll add only the ones you need.</p></div>
<div class="grid grid-cols-1 md:grid-cols-2 gap-6">
{module("gateway", "call", "Gateway", "An AI receptionist for enquiries. It will answer calls, texts and web chat at any hour, using your own information, and take down each enquiry and message for your team.", ["CALLS", "TEXTS", "WEB CHAT", "PASSED TO A PERSON"], ["Tells people it’s an AI, and answers only from what you’ve told it", "Takes down enquiries and messages, and sends them to your team", "Passes people to your team when they ask"])}
{module("peak", "workspace_premium", "Peak", "Recognition for good work. Carers will earn points for shifts, punctuality and praise, and choose a reward.", ["EARN POINTS", "PRAISE", "REWARDS"], ["Points for shifts, punctuality and praise", "Your team approves each reward", "A record of every point given and spent"])}
</div></section>
{TRY}
<section id="how" class="w-full scroll-mt-20 border-t border-border-editorial"><div class="{W} py-16 md:py-24">
<div class="max-w-2xl mb-12">{eyebrow("HOW IT WILL WORK")}<h2 class="{H2}">Your systems stay in charge.</h2><p class="font-body-lg text-ink-muted mt-3">An add-on won’t change your records directly. It asks your system, so your permissions, approvals and history still apply.</p></div>
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-px bg-border-editorial border border-border-editorial rounded-xl overflow-hidden">{"".join(cell(*s) for s in STEPS)}</div>
</div></section>
<section class="w-full border-t border-border-editorial"><div class="{W} py-16 md:py-24">
<div class="max-w-2xl mb-12">{eyebrow("WHERE IT RUNS")}<h2 class="{H2}">Use them where you already work.</h2><p class="font-body-lg text-ink-muted mt-3">Each add-on will open on its own or inside the platform you use.</p></div>
<div class="grid grid-cols-1 md:grid-cols-2 gap-px bg-border-editorial border border-border-editorial rounded-xl overflow-hidden">
{cell("hub", "", "On its own", "In the Elements app, alongside the systems you already have.")}
{cell("badge", "", "Inside Flowstate or Pleasant", "Next to your shifts, carers and clients, with the same sign-in.")}
</div></div></section>
<section id="custom" class="w-full scroll-mt-20 relative overflow-hidden bg-[{BAND}]">{GRID}<div class="relative z-10 {W} py-16 md:py-24 grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-12 items-center">
<div class="lg:col-span-8 flex flex-col items-start gap-4 min-w-0">{pill("CUSTOM BUILDS")}<h2 class="{H2_WHITE}">Have an idea? Let’s talk about building it.</h2><p class="font-body-lg text-white/80">Tell us the workflow you wish you had. If it’s a good fit, we can build it as an add-on for your organisation.</p>{check_list(["Private to your organisation", "The same signed links and event history as Gateway and Peak", "Connects to the systems you already use"], dark=True)}<a class="mt-2 inline-flex items-center gap-2 bg-white text-ink-primary font-body-sm font-medium px-6 py-3 rounded-full hover:bg-white/90 transition-all" href="{DEMO}"><span>Talk to us about a build</span>{ARROW}</a></div>
</div></section>
{feature("console", "THE APP", "One place for both.", "The Elements app will hold Gateway’s inbox, Peak’s rewards and your team.", ["An inbox of enquiries and messages to follow up", "Carers see their own points and ask for rewards", "Your team, with the systems you connect"], frame("app.jpg", "An early look at Gateway in the Elements app: conversations to follow up, and those waiting for a person"), flip=True)}
<section class="w-full border-t border-border-editorial"><div class="{W} py-16 md:py-24">
<div class="max-w-2xl mb-12">{eyebrow("SECURITY")}<h2 class="{H2}">Careful with people’s information.</h2></div>
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-px bg-border-editorial border border-border-editorial rounded-xl overflow-hidden">
{cell("block", "", "No direct changes", "Add-ons ask your system to act. Your rules decide.")}
{cell("lock", "", "Only where you allow", "Add-on screens open only inside the systems you choose.")}
{cell("verified", "", "Signed links", "Links and events are signed, so a copied or altered one can be refused.")}
{cell("history", "", "A clear history", "Events in and out are recorded, with whether they arrived.")}
</div></div></section>
{cta_band("Start with Flowstate.", "It’s in beta now. We’ll tell you when the add-ons are ready.", f'<a class="inline-flex items-center justify-center font-body-sm font-medium text-white hover:bg-white/10 border border-white/30 px-8 py-3.5 rounded-full transition-all" href="/flowstate/"><span>See Flowstate</span></a>')}
''')
write(ROOT / "index.html", "Elements add-ons, coming later | Aultrum", "Gateway will answer enquiries at any hour and Peak will reward the people who deliver care. Both are coming later, alongside Flowstate and Pleasant.", "", overview, TRY_JS)


# ---------------------------------------------------------------- Book a demo
demo = main_wrap(f'''<section class="w-full pt-10 pb-16 md:pt-16 md:pb-24 {W} grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-12 items-start">
<div class="lg:col-span-5 flex flex-col items-start gap-space-md min-w-0">{eyebrow("BOOK A DEMO")}<h1 class="{H1}">See it on a day like yours.</h1><p class="font-body-lg text-body-lg text-on-surface-variant">Pick a time that suits you and we’ll send a calendar invite.</p>
<div class="w-full mt-4">{eyebrow("WHAT WE'LL COVER")}{check_list(["A missed visit, from the first alert to a closed case", "Asking Associate who can cover a shift", "Qualifiers: what to fix or check before a shift starts", "Bringing in your carers and visits", "Your questions about price and the beta"])}</div>
<p class="font-body-sm text-body-sm text-ink-muted mt-2">Prefer email? <a class="text-ink-primary font-medium hover:underline" href="mailto:{CONTACT}?subject=Aultrum%20demo">{CONTACT}</a></p></div>
<div class="lg:col-span-7 min-w-0 bg-surface-container-lowest border border-border-editorial rounded-xl p-2 sm:p-4 shadow-sm"><div id="cal-elements-demo" style="width:100%;min-height:680px;overflow:auto"></div></div>
</section>''')
demo_js = '''<script>
  (function (C, A, L) { let p = function (a, ar) { a.q.push(ar); }; let d = C.document; C.Cal = C.Cal || function () { let cal = C.Cal; let ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement("script")).src = A; cal.loaded = true; } if (ar[0] === L) { const api = function () { p(api, arguments); }; const namespace = ar[1]; api.q = api.q || []; if (typeof namespace === "string") { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ["initNamespace", namespace]); } else p(cal, ar); return; } p(cal, ar); }; })(window, "https://app.cal.com/embed/embed.js", "init");
  Cal("init", "elementsdemo", { origin: "https://app.cal.com" });
  const email = new URLSearchParams(location.search).get("email") || undefined;
  Cal.ns.elementsdemo("inline", {
    elementOrSelector: "#cal-elements-demo",
    config: { layout: "month_view", useSlotsViewOnSmallScreen: "true", ...(email ? { email } : {}) },
    calLink: "addyadeyeri/flowstatedemo",
  });
  Cal.ns.elementsdemo("ui", { hideEventTypeDetails: false, layout: "month_view" });
</script>'''
write(ROOT / "book-a-demo" / "index.html", "Book a demo | Aultrum", "Book a demo of Flowstate, in beta. Bring a real problem from your rota and we’ll work through it with you.", "", demo, demo_js)


# ---------------------------------------------------------------- /canvas/ moved here
for old, new in [("canvas/index.html", "/elements/"), ("canvas/book-a-demo/index.html", "/elements/book-a-demo/")]:
    p = SITE / "public" / old
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved to Elements</title><link rel="canonical" href="https://aultrum.co.uk{new}"><meta http-equiv="refresh" content="0; url={new}"></head><body><p>Canvas is now <a href="{new}">Elements</a>.</p></body></html>\n', encoding="utf-8")
    print("wrote", p)
