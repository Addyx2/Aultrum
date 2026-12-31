"""The main site header: Platforms, Products, Pricing, Resources and Use Flowstate.

Edit the menu here, then run:  python3 scripts/site_header.py && npm run build:home-css
Writes the header, and the homepage's footer, into index.html and the pages that share it. Elements and
Pleasant keep their own menus, built from scripts/product_header.html.
Behaviour: public/assets/site-menu.js.
"""
import pathlib

SITE = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html"] + [f"public/{p}/index.html" for p in (
    "flowstate", "index", "numbers", "persona", "mantle", "privacy", "terms", "dpa",
    "statements", "statements/persona-intelligence", "statements/quality-yardstick")]
APP = "https://flowstate.aultrum.co.uk/login"

PLATFORMS = [
    ("Flowstate", "/flowstate/", "menu-flowstate.jpg", "Shifts, carers, packages and cases for care coordinators. In beta."),
    ("Pleasant", "/pleasant/", "menu-pleasant.jpg", "Rota, timesheets, payroll and invoicing for care staffing agencies."),
    ("Carer App", "/flowstate/#carer-app", "menu-carer-app.jpg", "Shifts, clock-in and timesheets on the carer's own phone."),
]
PRODUCTS = [
    ("Persona", "/persona/", "menu-persona.jpg", "Work with Associate, your care partner, on what needs you today."),
    ("Cases", "/flowstate/#cases", "menu-cases.jpg", "Take an incident from the first report to a recorded outcome."),
    ("Qualifiers", "/flowstate/#qualifiers", "menu-qualifiers.jpg", "See what to fix or check before a shift starts, and why."),
]
ELEMENTS = [("Elements add-ons", "/elements/")]
RESOURCES = [
    ("Statements", "/statements/", "What we think about judgement and quality."),
    ("Editorials", "/research/index.html", "Papers and short pieces on care work."),
    ("Manifesto", "/manifesto.html", "What we believe about care."),
    ("Vision", "/vision.html", "Our invitation to partners."),
]

ITEM = "inline-flex items-center gap-1 h-16 font-body-sm text-body-sm text-ink-dark hover:text-ink-primary aria-expanded:text-ink-primary aria-[current=page]:text-ink-primary transition-colors"
ICON = '<span class="material-symbols-outlined text-[18px] transition-transform" aria-hidden="true" data-chevron>expand_more</span>'


def cards(items):
    return '<ul class="grid grid-cols-3 gap-6">' + "".join(
        f'<li><a class="group block" href="{href}"><span class="block overflow-hidden rounded-xl aspect-[16/10] bg-[#5d72f0]"><img class="w-full h-full object-cover transition-transform duration-300 group-hover:scale-[1.03]" src="/img/home/{img}" alt="" width="960" height="600" loading="lazy"></span>'
        f'<span class="block mt-4 font-headline-sm text-headline-sm text-ink-dark group-hover:text-ink-primary transition-colors">{name}</span>'
        f'<span class="block mt-1 font-body-md text-body-md text-ink-muted max-w-[34ch]">{text}</span></a></li>'
        for name, href, img, text in items) + "</ul>"


def strip():
    links = "".join(f'<a class="text-ink-dark hover:text-ink-primary" href="{h}">{n}</a>' for n, h in ELEMENTS)
    return f'<div class="mt-7 pt-5 border-t border-border-editorial flex flex-wrap items-center gap-x-6 gap-y-2 font-body-sm text-body-sm"><span class="text-ink-muted">Coming later</span>{links}</div>'


def resources():
    return '<ul class="grid grid-cols-4 gap-6">' + "".join(
        f'<li><a class="group block border-t border-border-editorial pt-4" href="{h}"><span class="block font-headline-sm text-headline-sm text-ink-dark group-hover:text-ink-primary transition-colors">{n}</span><span class="block mt-1 font-body-md text-body-md text-ink-muted">{t}</span></a></li>'
        for n, h, t in RESOURCES) + "</ul>"


def top(name):
    key = name.lower()
    return f'<button type="button" class="{ITEM}" data-menu="{key}" aria-expanded="false" aria-controls="menu-{key}">{name}{ICON}</button>'


def panel(name, body):
    key = name.lower()
    return f'<div id="menu-{key}" class="hidden lg:block absolute inset-x-0 top-16 bg-surface border-b border-border-editorial shadow-[0_24px_40px_-28px_rgba(0,16,90,0.35)] max-h-[calc(100vh-4rem)] overflow-y-auto" role="group" aria-label="{name}" data-panel="{key}" hidden><div class="max-w-[1320px] mx-auto px-margin-lg pt-8 pb-9">{body}</div></div>'


def m_group(name, body):
    return f'<details class="border-b border-border-editorial" name="site-menu"><summary class="list-none [&::-webkit-details-marker]:hidden cursor-pointer py-4 flex items-center justify-between font-headline-sm text-headline-sm text-ink-dark">{name}<span class="material-symbols-outlined text-[20px]" aria-hidden="true">expand_more</span></summary><div class="pb-5 flex flex-col gap-4">{body}</div></details>'


def m_cards(items):
    return "".join(
        f'<a class="flex items-center gap-4" href="{h}"><img class="w-28 shrink-0 rounded-lg aspect-[16/10] object-cover" src="/img/home/{i}" alt="" width="960" height="600" loading="lazy"><span><span class="block font-body-md text-body-md font-medium text-ink-dark">{n}</span><span class="block mt-0.5 font-body-sm text-body-sm text-ink-muted">{t}</span></span></a>'
        for n, h, i, t in items)


def m_links(items):
    return "".join(f'<a class="font-body-md text-body-md text-ink-dark" href="{i[1]}">{i[0]}</a>' for i in items)


HEADER = f'''<header class="fixed top-0 left-0 right-0 z-50 bg-surface border-b border-border-editorial" data-site-header>
<div class="h-16 max-w-[1320px] mx-auto px-margin md:px-margin-md lg:px-margin-lg flex items-center justify-between gap-4">
<a class="flex items-center text-ink-primary" href="/" aria-label="Aultrum home"><span class="brand-logo h-5 sm:h-6" aria-hidden="true"></span></a>
<nav class="hidden lg:flex items-center gap-8" aria-label="Main">{top("Platforms")}{top("Products")}<a class="{ITEM}" href="/flowstate/#pricing">Pricing</a>{top("Resources")}</nav>
<div class="flex items-center gap-2 sm:gap-5">
<a class="hidden sm:inline-block font-body-sm text-body-sm text-ink-dark hover:text-ink-primary transition-colors" href="/elements/book-a-demo/">Book a demo</a>
<a class="inline-flex items-center bg-ink-primary text-on-primary font-body-sm text-body-sm font-medium px-4 py-2.5 rounded-full whitespace-nowrap hover:bg-primary transition-colors" href="{APP}">Use Flowstate</a>
<button type="button" class="lg:hidden w-10 h-10 rounded-full border border-border-editorial bg-surface-container-lowest text-ink-dark flex items-center justify-center shrink-0" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu" data-menu-button><span class="material-symbols-outlined text-[20px]" aria-hidden="true">menu</span></button>
</div></div>
{panel("Platforms", cards(PLATFORMS) + strip())}
{panel("Products", cards(PRODUCTS))}
{panel("Resources", resources())}
<div id="mobile-menu" class="lg:hidden border-t border-border-editorial bg-surface max-h-[calc(100dvh-4rem)] overflow-y-auto" hidden><nav class="max-w-[1320px] mx-auto px-margin md:px-margin-md pb-6 flex flex-col" aria-label="Menu">{m_group("Platforms", m_cards(PLATFORMS) + m_links([("Elements add-ons (coming later)", "/elements/")]))}{m_group("Products", m_cards(PRODUCTS))}<a class="border-b border-border-editorial py-4 font-headline-sm text-headline-sm text-ink-dark" href="/flowstate/#pricing">Pricing</a>{m_group("Resources", m_links(RESOURCES))}<a class="py-4 font-headline-sm text-headline-sm text-ink-primary" href="/elements/book-a-demo/">Book a demo</a></nav></div>
<script src="/assets/site-menu.js" defer></script></header>'''

if __name__ == "__main__":
    home = (SITE / "index.html").read_text(encoding="utf-8")
    footer = home[home.index("<footer"):home.index("</footer>") + 9]
    for page in PAGES:
        path = SITE / page
        s = path.read_text(encoding="utf-8")
        a, b = s.index("<header"), s.index("</header>") + 9
        s = s[:a] + HEADER + s[b:]
        a, b = s.index("<footer"), s.index("</footer>") + 9
        path.write_text(s[:a] + footer + s[b:], encoding="utf-8")
        print("header:", page)
