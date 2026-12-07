"""
personal_page.py

Builds my personal web page (HTML + CSS) from the data in the ME dictionary.
Same setup as family_page.py: the content lives in the dictionary and the
design lives in the CSS and the template functions.

Run it with:  python personal_page.py
It creates personal.html in the same folder. Open that file in a browser.
"""

from html import escape
from pathlib import Path

from site_menu import MENU_CSS, menu_html  # shared menu for all pages

# ---------------------------------------------------------------------------
# CONTENT: all my info lives here (no address, phone, or private details)
# ---------------------------------------------------------------------------
ME = {
    "name": "Angela",
    "headline": "Payroll Analyst · IT Adjunct Instructor · Lifelong Learner",
    "location": "Charlotte, North Carolina",
    "about": "I started my career in accounting and made the switch to IT. "
             "Today I work as a payroll analyst at Central Piedmont Community College (CPCC) "
             "and teach IT classes there part time. I love learning, and I'm "
             "always working toward the next degree or skill.",

    # Timeline: each item has a year, a type (school, work, or goal),
    # a title, a place, and a short description.
    "timeline": [
        {"year": "2012", "type": "school", "title": "Associate of Arts",
         "place": "Central Piedmont Community College (CPCC)",
         "text": "Where my college journey started."},
        {"year": "2015", "type": "school", "title": "M.S. in Accounting and Finance",
         "place": "UNC Charlotte",
         "text": "Built the accounting and finance foundation I still use every day."},
        {"year": "2016 – 2019", "type": "work", "title": "Associate Accountant",
         "place": "Compass Group",
         "text": "Trained managers with no accounting background on invoicing, "
                 "entering sales and inventory, and reconciling statements."},
        {"year": "2019 – Now", "type": "work", "title": "Payroll Analyst",
         "place": "CPCC",
         "text": "Audit payroll, reconcile benefits, and prepare journal entries."},
        {"year": "2026", "type": "school", "title": "Master of Information Technology",
         "place": "Western Governors University (WGU)",
         "text": "Made my career change into IT official."},
        {"year": "2026 – Now", "type": "work", "title": "IT Adjunct Instructor",
         "place": "CPCC",
         "text": "Teaching information technology classes part time."},
        {"year": "May 2027", "type": "school", "title": "AAS in Artificial Intelligence",
         "place": "CPCC",
         "text": "In progress. Learning Python, machine learning, chatbots and Azure AI."},
    ],

    "skills": [
        {"name": "Python", "emoji": "🐍",
         "text": "Writing programs for my AI classes, including the script that built this page."},
        {"name": "Excel", "emoji": "📊",
         "text": "Pivot tables and VLOOKUP for payroll audits and reconciliations."},
        {"name": "Ellucian", "emoji": "🏫",
         "text": "7 years of payroll work in Ellucian at CPCC."},
        {"name": "Azure AI", "emoji": "☁️",
         "text": "Hands-on labs with Azure AI services in my AI coursework."},
    ],

    "goals": [
        {"emoji": "🎓", "title": "Next degree",
         "text": "Start an associate degree in Information Technology: "
                 "Network Management & Cybersecurity."},
        {"emoji": "👩‍🏫", "title": "Next career step",
         "text": "Move into a full-time faculty position within the next year."},
    ],

    "hobbies": [
        {"emoji": "🏈", "title": "Football",
         "text": "Dallas Cowboys fan, every Sunday, win or lose.",
         "banner": "football"},
        {"emoji": "🎬", "title": "Movies",
         "text": "Action and horror movies are my favorites.",
         "banner": "movies"},
        {"emoji": "❤️", "title": "Family time",
         "text": "Spending time with my husband and our dog, Patrick.",
         "photo": "images/patrick.jpg",
         "photo_alt": "Patrick, a black and tan dog, smiling in the back seat of the car"},
    ],

    "family": [
        ("💑", "1", "Husband"),
        ("👧", "3", "Children"),
        ("👶", "2", "Grandchildren"),
        ("🐕", "1", "Dog named Patrick"),
    ],
}

# ---------------------------------------------------------------------------
# DESIGN: the CSS for the page (same style as the family page)
# ---------------------------------------------------------------------------
CSS = """
:root {
  --coral: #ff6b6b;
  --orange: #ffa94d;
  --yellow: #ffd43b;
  --teal: #20c997;
  --blue: #4dabf7;
  --purple: #9775fa;
  --ink: #2b2d42;
  --muted: #5c5f77;
  --bg: #fff9f2;
  --card: #ffffff;
  --radius: 18px;
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: "Nunito", "Segoe UI", system-ui, -apple-system, sans-serif;
  background: var(--bg);
  color: var(--ink);
  line-height: 1.6;
  font-size: 17px;
}

h1, h2, h3 { font-family: "Fredoka", "Nunito", system-ui, sans-serif; line-height: 1.2; }

/* ---------- Header ---------- */
header {
  background: linear-gradient(135deg, var(--purple), var(--blue) 50%, var(--teal));
  color: #fff;
  text-align: center;
  padding: 3.5rem 1.25rem 4.5rem;
  clip-path: polygon(0 0, 100% 0, 100% 88%, 0 100%);
}
.monogram {
  width: 96px; height: 96px; margin: 0 auto; border-radius: 50%;
  display: grid; place-items: center;
  font-family: "Fredoka", sans-serif; font-size: 3rem; font-weight: 700;
  background: rgba(255,255,255,0.22); border: 4px solid rgba(255,255,255,0.7);
}
header h1 { font-size: clamp(2.4rem, 8vw, 3.8rem); margin: 0.5rem 0 0.3rem; text-shadow: 0 3px 0 rgba(0,0,0,0.12); }
header p { font-size: 1.1rem; opacity: 0.95; }
header .home { display: inline-block; margin-top: 0.8rem; background: rgba(255,255,255,0.25);
  padding: 0.3rem 0.9rem; border-radius: 999px; font-size: 0.95rem; }

/* ---------- Navigation ---------- */
nav {
  position: sticky; top: 0; z-index: 10;
  background: rgba(255,249,242,0.92);
  backdrop-filter: blur(6px);
  display: flex; justify-content: center; flex-wrap: wrap; gap: 0.5rem;
  padding: 0.7rem 0.5rem;
  border-bottom: 1px solid #f1e4d6;
}
nav a {
  text-decoration: none; color: var(--ink); font-weight: 700; font-size: 0.95rem;
  padding: 0.4rem 0.9rem; border-radius: 999px; background: #fff;
  box-shadow: 0 2px 6px rgba(0,0,0,0.06);
}
nav a:hover, nav a:focus { background: var(--ink); color: #fff; }

/* ---------- Sections ---------- */
main { max-width: 1100px; margin: 0 auto; padding: 1rem 1.25rem 3rem; }
section { margin-top: 2.8rem; scroll-margin-top: 4.5rem; }
section > h2 { font-size: 1.9rem; margin-bottom: 1.2rem; display: flex; align-items: center; gap: 0.6rem; }
section > h2::after { content: ""; flex: 1; height: 4px; border-radius: 4px;
  background: linear-gradient(90deg, var(--accent, var(--coral)), transparent); }

.grid { display: grid; gap: 1.2rem; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }

.card {
  background: var(--card);
  border-radius: var(--radius);
  padding: 1.4rem;
  box-shadow: 0 6px 18px rgba(43,45,66,0.08);
  border-top: 6px solid var(--accent, var(--coral));
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.card:hover { transform: translateY(-4px); box-shadow: 0 10px 24px rgba(43,45,66,0.12); }
.card h3 { font-size: 1.3rem; }
.card p { margin-top: 0.4rem; }
.label { color: var(--muted); font-size: 0.95rem; }

.avatar {
  width: 60px; height: 60px; border-radius: 50%;
  display: grid; place-items: center; font-size: 1.9rem;
  background: var(--accent-soft, #ffe3e3); margin-bottom: 0.8rem;
}

/* Photo at the top of a card (used for Patrick) */
.card:has(.card-photo) { overflow: hidden; }
.card-photo {
  display: block; width: calc(100% + 2.8rem); margin: -1.4rem -1.4rem 1rem;
  aspect-ratio: 4 / 3; object-fit: cover; object-position: center 30%;
}

/* CSS-drawn banners for the Football and Movies cards (no outside images) */
.card:has(.card-banner) { overflow: hidden; }
.card-banner {
  position: relative; display: grid; place-items: center;
  height: 160px; margin: -1.4rem -1.4rem 1rem; font-size: 3.6rem;
}
.banner-football {
  /* white yard lines over a navy-to-silver background */
  background:
    repeating-linear-gradient(90deg, transparent 0 52px, rgba(255,255,255,0.45) 52px 55px),
    linear-gradient(135deg, #0b2a5b, #1f4f9c 55%, #b7bcc2);
  text-shadow: 0 6px 12px rgba(0,0,0,0.35);
}
.banner-movies {
  /* dark, spooky glow with film-strip holes on the top and bottom */
  background: radial-gradient(circle at 50% 55%, #5f1a2c 0%, #1b0f1f 55%, #0b0b10 100%);
  text-shadow: 0 0 18px rgba(255,80,80,0.6);
}
.banner-movies::before, .banner-movies::after {
  content: ""; position: absolute; left: 0; right: 0; height: 20px;
  background:
    repeating-linear-gradient(90deg, #f1f1f1 0 12px, transparent 12px 26px) center / 100% 10px no-repeat,
    #000;
}
.banner-movies::before { top: 0; }
.banner-movies::after  { bottom: 0; }

/* Life section: hobby cards stacked on the left, photo card on the right */
@media (min-width: 700px) {
  .life .grid { grid-template-columns: 1fr 1fr; }
  .life .card:has(.card-photo) { grid-column: 2; grid-row: 1 / span 2; }
  .life .card { display: flex; flex-direction: column; justify-content: center; }
  .life .card:has(.card-photo), .life .card:has(.card-banner) { justify-content: flex-start; }
}

/* Color themes for each section */
.about    { --accent: var(--purple); --accent-soft: #e5dbff; }
.journey  { --accent: var(--blue);   --accent-soft: #d0ebff; }
.skills   { --accent: var(--teal);   --accent-soft: #c3fae8; }
.goals    { --accent: var(--orange); --accent-soft: #ffe8cc; }
.life     { --accent: var(--coral);  --accent-soft: #ffe3e3; }

.about-box {
  background: var(--card); border-radius: var(--radius); padding: 1.6rem;
  box-shadow: 0 6px 18px rgba(43,45,66,0.08); border-left: 6px solid var(--purple);
  font-size: 1.1rem; max-width: 75ch;
}

/* ---------- Timeline ---------- */
.legend { display: flex; flex-wrap: wrap; gap: 0.6rem; margin-bottom: 1.2rem; }
.legend span { font-size: 0.85rem; font-weight: 800; padding: 0.25rem 0.8rem; border-radius: 999px; }

.timeline { position: relative; list-style: none; max-width: 820px; }
.timeline::before {
  content: ""; position: absolute; left: 19px; top: 6px; bottom: 6px; width: 4px;
  border-radius: 4px; background: linear-gradient(var(--purple), var(--blue), var(--teal));
}
.timeline li { position: relative; padding-left: 3.4rem; margin-bottom: 1.3rem; }
.timeline .dot {
  position: absolute; left: 0; top: 0.9rem; width: 42px; height: 42px; border-radius: 50%;
  display: grid; place-items: center; font-size: 1.2rem;
  background: var(--type-color); color: #fff; box-shadow: 0 0 0 5px var(--bg);
}
.timeline .card { border-top: none; border-left: 6px solid var(--type-color); }
.timeline .year {
  display: inline-block; font-weight: 800; font-size: 0.85rem; letter-spacing: 0.03em;
  padding: 0.15rem 0.7rem; border-radius: 999px; background: var(--type-soft); margin-bottom: 0.4rem;
}
.timeline .place { font-weight: 700; color: var(--muted); }

.type-school { --type-color: var(--blue);   --type-soft: #d0ebff; }
.type-work   { --type-color: var(--orange); --type-soft: #ffe8cc; }
.in-progress .year::after { content: " · in progress"; }

/* ---------- Family numbers ---------- */
.stats { display: grid; gap: 1rem; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); margin-top: 1.2rem; }
.stat {
  background: linear-gradient(135deg, var(--coral), var(--orange));
  color: #fff; border-radius: var(--radius); padding: 1.2rem; text-align: center;
}
.stat .big { font-family: "Fredoka", sans-serif; font-size: 2.2rem; font-weight: 700; line-height: 1.1; }
.stat .emoji { font-size: 1.6rem; }

/* ---------- Footer ---------- */
footer { text-align: center; padding: 2rem 1rem; color: var(--muted); font-size: 0.95rem; }

/* ---------- Phones ---------- */
@media (max-width: 600px) {
  body { font-size: 16px; }
  header { padding: 2.5rem 1rem 3.5rem; }
  nav a { font-size: 0.85rem; padding: 0.35rem 0.7rem; }
  section > h2 { font-size: 1.55rem; }
  .card { padding: 1.15rem; }
  .card-photo, .card-banner { width: calc(100% + 2.3rem); margin: -1.15rem -1.15rem 1rem; }
  .timeline li { padding-left: 3rem; }
}

@media (prefers-reduced-motion: reduce) {
  .card { transition: none; }
  .card:hover { transform: none; }
}
"""


# ---------------------------------------------------------------------------
# TEMPLATE FUNCTIONS: turn the dictionary data into HTML pieces
# ---------------------------------------------------------------------------
def e(text):
    """Escape text so special characters like & and < show up correctly."""
    return escape(str(text))


TYPE_ICONS = {"school": "🎓", "work": "💼"}

# Big emoji shown in the middle of each CSS banner
BANNER_ICONS = {"football": "🏈", "movies": "🍿"}


def timeline_item(item):
    extra = " in-progress" if "In progress" in item["text"] else ""
    return f"""
        <li class="type-{item['type']}{extra}">
          <div class="dot">{TYPE_ICONS[item['type']]}</div>
          <div class="card">
            <span class="year">{e(item['year'])}</span>
            <h3>{e(item['title'])}</h3>
            <div class="place">{e(item['place'])}</div>
            <p class="label">{e(item['text'])}</p>
          </div>
        </li>"""


def simple_card(item):
    """Card with an emoji, a title and a short description.
    Used for skills, goals and hobbies."""
    title = item.get("name") or item.get("title")
    # If the item has a photo, show it at the top of the card
    photo = ""
    if "photo" in item:
        photo = (f'<img class="card-photo" src="{e(item["photo"])}" '
                 f'alt="{e(item.get("photo_alt", title))}" loading="lazy">')
    # If the item has a banner, draw a colorful picture made with CSS
    if "banner" in item:
        photo = (f'<div class="card-banner banner-{e(item["banner"])}" '
                 f'aria-hidden="true">{BANNER_ICONS.get(item["banner"], "")}</div>')
    return f"""
      <article class="card">
        {photo}
        <div class="avatar">{item['emoji']}</div>
        <h3>{e(title)}</h3>
        <p class="label">{e(item['text'])}</p>
      </article>"""


def stat_box(stat):
    emoji, number, label = stat
    return f"""
        <div class="stat">
          <div class="emoji">{emoji}</div>
          <div class="big">{e(number)}</div>
          <div>{e(label)}</div>
        </div>"""


def build_page(me):
    """Put all the pieces together into one full HTML page."""
    timeline_html = "".join(timeline_item(t) for t in me["timeline"])
    skills_html = "".join(simple_card(s) for s in me["skills"])
    goals_html = "".join(simple_card(g) for g in me["goals"])
    hobbies_html = "".join(simple_card(h) for h in me["hobbies"])
    family_html = "".join(stat_box(f) for f in me["family"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{e(me['name'])} | Personal Page</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;700&family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
  <style>{CSS}{MENU_CSS}</style>
</head>
<body>{menu_html("personal.html")}
  <header>
    <div class="monogram">{e(me['name'][0])}</div>
    <h1>Hi, I'm {e(me['name'])}!</h1>
    <p>{e(me['headline'])}</p>
    <span class="home">📍 {e(me['location'])}</span>
  </header>

  <nav>
    <a href="#about">About</a>
    <a href="#journey">My Journey</a>
    <a href="#skills">Skills</a>
    <a href="#goals">Goals</a>
    <a href="#life">Life</a>
  </nav>

  <main>
    <section id="about" class="about">
      <h2>👋 About Me</h2>
      <div class="about-box">{e(me['about'])}</div>
    </section>

    <section id="journey" class="journey">
      <h2>🛤️ My Journey</h2>
      <div class="legend">
        <span class="type-school" style="background:var(--type-soft)">🎓 Education</span>
        <span class="type-work" style="background:var(--type-soft)">💼 Career</span>
      </div>
      <ol class="timeline">{timeline_html}
      </ol>
    </section>

    <section id="skills" class="skills">
      <h2>🛠️ Skills</h2>
      <div class="grid">{skills_html}
      </div>
    </section>

    <section id="goals" class="goals">
      <h2>🚀 What's Next</h2>
      <div class="grid">{goals_html}
      </div>
    </section>

    <section id="life" class="life">
      <h2>🏡 Life Outside Work</h2>
      <div class="grid">{hobbies_html}
      </div>
      <div class="stats">{family_html}
      </div>
    </section>
  </main>

  <footer>
    Built with Python by {e(me['name'])} 💜
  </footer>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# MAIN: build the page and save it to a file
# ---------------------------------------------------------------------------
def main():
    output_file = Path("personal.html")
    output_file.write_text(build_page(ME), encoding="utf-8")
    print(f"Done! Created {output_file.resolve()}")


if __name__ == "__main__":
    main()
