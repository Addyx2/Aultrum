"""Social care in numbers: the homepage section (replaces Pleasant) and the page at /numbers/.

Run:  python3 scripts/numbers.py && python3 scripts/site_header.py
Every figure below was read in the publisher's own report on 24 December 2026.
Say which nation a figure covers: most care statistics are for England only.
"""
import pathlib
import re

SITE = pathlib.Path(__file__).resolve().parent.parent
GOOSE = "M-14-1.2Q-5-4.2 5-2.4 11-1.6 17-3.4 19.6-4 22.6-2.2 18-1.2 13 .4 5 4-5 2ZM5-1Q3-10-10-16-6-5-7 1ZM6-1.6Q7-9 1-14-1-6-3-1Z"
# number, people (or jobs), short label, heading, explanation, source name, source address
FACTS = [
    ("5.8m", 5_800_000, "unpaid carers in the UK", "People in the UK look after a relative or friend, unpaid.",
     "The figure brings together the most recent census in each UK nation. Of these carers, 1.7 million give 50 hours or more a week.",
     "Carers UK, Key facts and figures", "https://www.carersuk.org/policy-and-research/key-facts-and-figures/"),
    ("1.59m", 1_590_000, "filled jobs in adult social care in England", "Jobs in adult social care in England were filled in 2025/26, the most recorded so far.",
     "That is 22,000 more than the year before. Another 96,000 posts were empty.",
     "Skills for Care, The size and structure of the adult social care sector and workforce in England, 2026", "https://www.skillsforcare.org.uk/sizeandstructure"),
    ("889,000", 889_000, "people given long&#8209;term support by councils in England", "People in England had long-term support from their council in 2024 to 2025.",
     "Two in three of those whose living arrangements were recorded were living at home or with family. Councils also received 2.02 million requests for support from people new to social care.",
     "Department of Health and Social Care, Adult social care activity report, England: 2024 to 2025", "https://www.gov.uk/government/statistics/adult-social-care-activity-report-england-2024-to-2025"),
    ("1.7m", 1_700_000, "people aged 85 and over in the UK in 2022", "People in the UK were aged 85 or over in the middle of 2022.",
     "They made up 2.5% of the population.",
     "Office for National Statistics, National population projections: 2022-based", "https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationprojections/bulletins/nationalpopulationprojections/2022based"),
    ("3.3m", 3_300_000, "people aged 85 and over in the UK by 2047, if trends continue", "People in the UK are projected to be 85 or over by the middle of 2047.",
     "That is nearly double the number in 2022, and 4.3% of the population. It is a projection of what happens if recent trends continue, not a forecast.",
     "Office for National Statistics, National population projections: 2022-based", "https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationprojections/bulletins/nationalpopulationprojections/2022based"),
]
MONEY = [
    ("£184bn", 0, "", "Is what unpaid care in the UK is worth in a year.",
     "Researchers estimated what it would cost to replace the support that unpaid carers give.",
     "Centre for Care, reported by Carers UK, Key facts and figures", "https://www.carersuk.org/policy-and-research/key-facts-and-figures/"),
    ("£31.6bn", 0, "", "Was spent by councils in England on adult social care in 2025 to 2026.",
     "That is £2.3 billion, or 8%, more than the year before in cash terms. It includes what people paid towards their own care.",
     "Department of Health and Social Care, Adult social care finance report, England: 2025 to 2026", "https://www.gov.uk/government/statistics/adult-social-care-finance-report-england-2025-to-2026"),
]
ARROW = '<svg viewBox="0 0 44 20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M0 10h42M33 1l9 9-9 9"/></svg>'

facts = "".join(f'<li><button type="button" data-n="{round(n / 50_000)}" aria-pressed="false"><b>{b}</b><span>{t}</span></button></li>' for b, n, t, *_ in FACTS)
HOME = f'''<!-- NUMBERS: written by scripts/numbers.py -->
<section id="numbers" class="nm nm-home"><div class="nm-wrap"><h2>Every society is dependent on rapid and quality social care.</h2><ul class="nm-facts">{facts}</ul></div>
<div class="nm-sky"><canvas role="img" aria-label="A flock of geese in flight. Each goose stands for 50,000 people or jobs, so the flock changes with the number chosen."></canvas><div class="nm-key"><div class="nm-wrap"><p>Each goose is 50,000 people or jobs</p><button type="button" data-pause>Pause</button></div></div></div>
<div class="nm-wrap nm-pub"><div><h3>Publications</h3><p><strong>Social Care in Numbers.</strong> We measure the progress of social care as a means of informing the needs of adult care in the UK.</p></div><a class="nm-go" href="/numbers/">aultrum.co.uk/numbers{ARROW}</a></div>
<script src="/assets/flock.js" defer></script></section>
<!-- /NUMBERS -->
'''
page = SITE / "index.html"
s = page.read_text(encoding="utf-8")
if 'id="pleasant"' in s:
    a = s.rindex("<!-- ====", 0, s.index('<section id="pleasant"'))
    b = s.index("</section>", a) + len("</section>\n")
    s = s[:a] + HOME + s[b:]
else:
    s = re.sub(r"<!-- NUMBERS:.*?<!-- /NUMBERS -->\n", lambda _: HOME, s, flags=re.S)
if "numbers.css" not in s:
    s = s.replace('<link rel="stylesheet" href="/assets/highlights.css">', '<link rel="stylesheet" href="/assets/highlights.css">\n<link rel="stylesheet" href="/assets/numbers.css">')
page.write_text(s, encoding="utf-8")


def geese(n):
    """One goose for each 100,000, in rows of twenty."""
    count, cols = round(n / 100_000), 20
    rows = -(-count // cols)
    birds = "".join(f'<use href="#goose" x="{18 + i % cols * 46}" y="{18 + i // cols * 30}"/>' for i in range(count))
    return f'<svg class="np-geese" viewBox="0 0 {cols * 46} {rows * 30}" aria-hidden="true">{birds}</svg>'


def entry(b, n, _t, h, p, src, url):
    return f'<li><b>{b}</b><div><h2>{h}</h2><p>{p}</p>{geese(n) if n else ""}<p class="src">Source: <a href="{url}">{src}</a></p></div></li>'


flow = (SITE / "public/flowstate/index.html").read_text(encoding="utf-8")
footer = flow[flow.index("<footer"):flow.index("</footer>") + 9]
PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Social care in numbers | Aultrum</title>
<meta name="description" content="Seven figures on adult social care in the UK, each with its source: who gives care, who receives it, and what it costs.">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&family=Space+Grotesk:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,400,0,0&display=block">
<link rel="stylesheet" href="/assets/home.css">
<link rel="stylesheet" href="/assets/numbers.css">
</head>
<body class="bg-surface font-body-md text-body-md text-on-surface antialiased">
<header></header><main class="nm pt-16"><svg width="0" height="0" style="position:absolute" aria-hidden="true"><path id="goose" d="{GOOSE}"/></svg>
<article class="np"><div class="nm-wrap"><h1>Social care in numbers</h1><p class="np-lead">We measure the progress of social care as a means of informing the needs of adult care in the UK. These are the figures we start from, and where each one comes from.</p><p class="np-meta">Published by Aultrum on 24 December 2026. In the pictures, each goose is 100,000 people or jobs.</p>
<ol class="np-list">{"".join(entry(*f) for f in FACTS + MONEY)}</ol></div>
<section class="np-notes"><div class="nm-wrap"><h2>How to read these</h2><ul><li>Social care is run separately in England, Scotland, Wales and Northern Ireland, and each counts it differently. Where a figure is for England only, we say so.</li><li>The figures come from different years, because that is when each was last published. Don’t add them together.</li><li>We didn’t collect these figures ourselves. If one is out of date, <a href="/elements/book-a-demo/">tell us</a> and we’ll correct it.</li></ul></div></section></article>
</main>{footer}
</body>
</html>
'''
out = SITE / "public/numbers/index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(PAGE, encoding="utf-8")
print("numbers written")
