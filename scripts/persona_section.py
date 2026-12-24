"""Writes the Persona section into the homepage (index.html), as its third section.

Run:  python3 scripts/persona_section.py
Styles: public/assets/persona-section.css. Opening a tile: public/assets/persona-section.js.
Say only what Flowstate does: care-records systems connect by file, not directly (Flowstate's
lib/integrations/catalog.ts), and Persona suggests changes that a person confirms.
"""
import pathlib
import re

PAGE = pathlib.Path(__file__).resolve().parent.parent / "index.html"
OPEN = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 3h5v5M17 3l-5.5 5.5M8 17H3v-5M3 17l5.5-5.5"/></svg>'
CLOSE = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 4l12 12M16 4L4 16"/></svg>'


def card(inner, cls=""):
    return f'<div class="pz-c {cls}">{inner}</div>'


def line(a, b="", sub=""):
    return f'<div class="pz-r"><span>{a}{f"<small>{sub}</small>" if sub else ""}</span>{b}</div>'


def tag(t, c=""):
    return f'<em class="{c}">{t}</em>'


BTNS = '<div class="pz-b"><i class="go">Confirm</i><i>Decline</i></div>'
propose = card('<p class="pz-q">Proposed change</p><p class="pz-s">Book Mark Ellis for Mr D., Thursday 18:00 to 19:00</p>' + BTNS)
ask = card('<p class="pz-say">Who can cover Mr D. tonight?</p><p>Two carers are free and know Mr D. Mark is closest, at 1.2 miles.</p>')
add = card('<p class="pz-s">Add to your question</p>' + line("Thursday 18:00, Mr D.", tag("Shift")) + line("Mark Ellis", tag("Carer")) + line("Visit not checked in", tag("Case")))
today = card('<p class="pz-s">Needs you today</p>' + line("Mrs A. isn’t checked in", tag("Late", "bad"), "Due at 08:00") + line("Oakwood House, open shift", tag("Open", "warn"), "Saturday, 08:00") + line("One worker check expires", tag("Friday"), "Priya N."))
rounds = card('<p class="pz-s">Thursday</p>' + line("Booked Mark Ellis for Mr D.", tag("08:56"), "You confirmed") + line("Mrs A. wasn’t checked in", tag("08:16"), "Watch came true") + line("Morning cover check ran", tag("07:30"), "Routine"))
tasks = card('<p class="pz-s">Tasks</p>' + line("Ring Oakwood House about Saturday", tag("Done", "ok")) + line("Check Priya’s renewal has arrived", tag("To do")) + line("Confirm next week’s rota", tag("To do")))
watch = card(line("Morning cover check", tag("On", "ok"), "Weekdays at 07:30") + line("A visit isn’t checked in on time", tag("On", "ok"), "Checked every 15 minutes") + line("A shift is still open the day before", tag("On", "ok"), "Checked every 15 minutes"))
alert = card('<p class="pz-q">08:16, watch came true</p><p class="pz-s">Mrs A.’s 08:00 visit isn’t checked in yet</p><p>Ring the carer, or open an attendance case.</p>')
texts = card('<p class="pz-q">Text to four carers</p><p class="pz-m">Can you cover Thursday 18:00 to 19:00? Reply YES to take it.</p><p class="pz-m me">YES</p>' + line("Mark is booked", tag("17:05", "ok")))
waves = card('<p class="pz-s">Thursday, 18:00</p>' + line("First four carers", tag("Texted"), "17:02") + line("Next four carers", tag("Not needed"), "Would have gone if nobody replied"))
files = card('<p class="pz-s">visits.csv</p>' + line("Date and time", tag("Brought in", "ok")) + line("Who the visit is for", tag("Brought in", "ok")) + line("Care notes", tag("Left out")) + line("Medication", tag("Left out")))
ring = "".join(f'<li style="--a:{a}deg"{" class=p" if n == "Persona" else ""}>{n}</li>' for n, a in (("Persona", -90), ("Rotas", -30), ("Open shifts", 30), ("Invoices", 90), ("Cases", 150), ("Carers", 210)))
orbit = f'<div class="pz-orbit"><i class="ring"></i><i class="beam"></i><div class="core"><p class="pz-s">Your care-records system</p><p>Care plans, notes and medication stay here</p><p class="out">Visit times come out, by file</p></div><ul>{ring}</ul></div>'

# key, tile class, heading, tile drawing, line under the heading when open, points, second drawing
FUNCTIONS = [
    ("associate", "wide art", "Ask Associate, your care partner, and get a next step", ask + propose,
     "Ask in plain words, or add the shift, carer or case you mean. Associate answers from what’s already in Flowstate.",
     ["Open it from any screen", "See each change before it happens", "Confirm or decline, side by side", "Its bookings go through the same checks as yours"], add),
    ("today", "deep", "See what needs you first", today,
     "Late visits, open shifts and expiring checks come together in one list, so you don’t have to go looking.",
     ["Most urgent at the top", "Drawn from your own shifts, carers and cases", "Open any line to deal with it"], alert),
    ("routines", "mint", "Set checks that run without you", watch,
     "A routine does a job at a set time. A watch looks out for something and tells you when it happens.",
     ["Routines at the time you choose", "Watches checked every 15 minutes", "Alerts in Flowstate, plus email or text if you want them"], alert),
    ("pushbots", "blue", "Fill a shift by text", texts,
     "A Pushbot texts carers who fit the shift, a few at a time. The first eligible carer to reply YES is booked.",
     ["Only carers who pass the booking checks", "Goes to the next few if nobody replies", "Stops as soon as the shift is filled"], waves),
    ("rounds", "sand", "Look back at what was done", rounds,
     "Rounds is the dated history of Associate’s work: changes you confirmed, routines that ran, and tasks finished.",
     ["See what happened, when, and who it was about", "Tick off your own tasks beside it", "Go back to any day"], tasks),
    ("records", "full", "Works around the care-records system you already have", orbit,
     "Keep your care-records system, or EMR, for care. Persona and Flowstate handle the people and visits around it. Today, visits come across as a file you export. There’s no direct connection yet.",
     ["Bring in visits from Birdie, PASS, Access, Nourish, CareLineLive or any spreadsheet", "Columns about health or needs are left out", "Care notes and plans never come into Flowstate"], files),
]


def tile(key, cls, head, art, *_):
    extra = "<p>Care records stay where they are. Persona handles the day around them.</p>" if key == "records" else ""
    return f'<li class="pz-t {cls}" data-tile="{key}"><div class="pz-h"><h3><button type="button" data-open="pz-{key}" aria-haspopup="dialog">{head}</button></h3>{extra}</div><span class="pz-x">{OPEN}</span><div class="pz-a" aria-hidden="true">{art}</div></li>'


def dialog(key, cls, head, art, lead, points, second):
    names = '<p class="pz-n">These are other companies’ products. Aultrum isn’t partnered with them.</p>' if key == "records" else ""
    look = cls.split()[-1]
    return f'<dialog class="pz-d" id="pz-{key}" aria-labelledby="pz-{key}-h"><div class="pz-in"><button type="button" class="pz-x" data-close aria-label="Close">{CLOSE}</button><div class="pz-top"><div><h3 id="pz-{key}-h">{head}</h3><p>{lead}</p><div class="pz-go"><a href="/persona/">Explore Persona</a><a href="/elements/book-a-demo/">Book a demo</a></div></div><div><ul>{"".join(f"<li>{p}</li>" for p in points)}</ul>{names}</div></div><div class="pz-two" aria-hidden="true"><div class="pz-a {look}">{art}</div><div class="pz-a {"blue" if look in ("art", "mint", "full", "sand") else "pale"}">{second}</div></div></div></dialog>'


SECTION = f'''<!-- PERSONA: written by scripts/persona_section.py -->
<section id="persona" class="pz"><div class="pz-wrap"><h2><strong>One partner for the whole care day.</strong> Persona works across your carers, visits and agencies, and around the care-records system you already use.</h2>
<ul class="pz-g">{"".join(tile(*f) for f in FUNCTIONS)}</ul><p class="pz-n">Persona is part of Flowstate, in beta. Names in the pictures are examples. Persona isn’t an emergency service: if someone is in danger, ring 999.</p></div>
{"".join(dialog(*f) for f in FUNCTIONS)}<script src="/assets/persona-section.js" defer></script></section>
<!-- /PERSONA -->
'''
s = PAGE.read_text(encoding="utf-8")
if "<!-- PERSONA:" in s:
    s = re.sub(r"<!-- PERSONA:.*?<!-- /PERSONA -->\n", lambda _: SECTION, s, flags=re.S)
else:  # takes the place of the old Elements section
    a = s.rindex("<!-- ====", 0, s.index('<section id="elements"'))
    s = s[:a] + SECTION + s[s.index("<!-- FEATURES:"):]
if "persona-section.css" not in s:
    s = s.replace('<link rel="stylesheet" href="/assets/numbers.css">', '<link rel="stylesheet" href="/assets/numbers.css">\n<link rel="stylesheet" href="/assets/persona-section.css">')
PAGE.write_text(s, encoding="utf-8")
print("persona section written")
