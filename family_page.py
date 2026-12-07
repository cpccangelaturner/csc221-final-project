"""
family_page.py

Builds a family web page (HTML + CSS) from the data in the FAMILY dictionary.
The content lives in the dictionary and the design lives in the CSS and the
HTML template functions, so you can change one without touching the other.

Run it with:  python family_page.py
It creates family.html in the same folder. Open that file in a browser.
"""

from html import escape
from pathlib import Path

from site_menu import MENU_CSS, menu_html  # shared menu for all pages

# ---------------------------------------------------------------------------
# CONTENT: all the family info lives here (the family is fictional)
# ---------------------------------------------------------------------------
FAMILY = {
    "last_name": "Carter",
    "tagline": "Five people, three pets, and one very full calendar.",
    "hometown": "Charlotte, North Carolina",
    "parents": [
        {
            "name": "James Carter",
            "role": "Dad",
            "emoji": "👨",
            "occupation": "Civil Engineer",
            "details": "Designs roads and bridges for the city. Weekend grill master "
                       "and the family's official fixer of squeaky doors.",
        },
        {
            "name": "Lisa Carter",
            "role": "Mom",
            "emoji": "👩",
            "occupation": "Dental Hygienist (part time)",
            "details": "Works three days a week at a family dental office. Runs the "
                       "family calendar and coaches the church choir on Wednesdays.",
        },
    ],
    "children": [
        {
            "name": "Maya",
            "age": 19,
            "emoji": "🎓",
            "status": "Away at college",
            "school": "Sophomore at Blue Ridge State University, studying nursing",
            "activities": [
                "Member of the Student Nurses Association",
                "Plays intramural volleyball",
                "Dean's List, fall and spring semesters",
                "Part-time job at the campus coffee shop",
            ],
        },
        {
            "name": "Jordan",
            "age": 16,
            "emoji": "🏀",
            "status": "High school junior",
            "school": "Eastfield High School",
            "activities": [
                "Varsity basketball (shooting guard)",
                "Robotics Club, programming team",
                "Science Fair 1st place, regional level",
                "Part-time job bagging groceries on weekends",
            ],
        },
        {
            "name": "Lily",
            "age": 11,
            "emoji": "🎨",
            "status": "5th grader",
            "school": "Maple Grove Elementary",
            "activities": [
                "Art Club and school yearbook helper",
                "Plays recreation league soccer",
                "Won the school Reading Challenge (42 books!)",
                "Takes piano lessons on Tuesdays",
            ],
        },
    ],
    "pets": [
        {
            "name": "Biscuit",
            "kind": "Golden Retriever",
            "emoji": "🐕",
            "about": "Loves tennis balls, car rides, and stealing socks.",
        },
        {
            "name": "Pepper",
            "kind": "Gray Tabby Cat",
            "emoji": "🐈",
            "about": "Naps in sunny windows and ignores everyone until dinner time.",
        },
        {
            "name": "Bubbles",
            "kind": "Goldfish",
            "emoji": "🐠",
            "about": "Lily's fish. Has outlived two fish tanks.",
        },
    ],
    "vacation": {
        "place": "Outer Banks, North Carolina",
        "when": "Summer 2026",
        "summary": "We rented a beach house for a week. Maya came home from "
                   "college so all five of us could go, and Biscuit came too!",
        "highlights": [
            ("🏖️", "Beach days", "Boogie boarding, sandcastles, and a lot of sunscreen."),
            ("🗼", "Lighthouse climb", "We climbed all the steps of the Cape Hatteras Lighthouse."),
            ("🪁", "Kite flying", "Flew kites on the big sand dunes at Jockey's Ridge."),
            ("🐎", "Wild horses tour", "Took a 4x4 tour in Corolla and saw wild horses on the beach."),
            ("✈️", "Wright Brothers Memorial", "Jordan's favorite stop. He read every sign."),
            ("🦐", "Seafood dinner", "Fresh shrimp and hushpuppies on our last night."),
        ],
        # Photos live in the "images" folder next to family.html.
        # Each photo has: file name, caption, and alt text (for screen readers).
        "photos": [
            ("images/beach.jpg", "Our beach",
             "Wide sandy beach with dunes, umbrellas and blue ocean"),
            ("images/biscuit_on_the_beach.jpg", "Biscuit's best day ever",
             "Golden retriever smiling on the beach at sunset"),
            ("images/hightway.jpg", "The drive down Highway 12",
             "Aerial view of a narrow strip of island with a road between the sound and the ocean"),
            ("images/ferry.jpg", "Riding the Hatteras ferry",
             "White car ferry with people on deck crossing the water"),
            ("images/wright_bros.jpg", "Wright Brothers Memorial",
             "Bronze sculpture of the first airplane with the white monument on a hill behind it"),
            ("images/lighthouse.jpg", "Top of the lighthouse",
             "Black and white striped lighthouse with the ocean behind it"),
        ],
    },
}

# ---------------------------------------------------------------------------
# DESIGN: the CSS for the page (colors, fonts, layout)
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
  background: linear-gradient(135deg, var(--coral), var(--orange) 45%, var(--yellow));
  color: #fff;
  text-align: center;
  padding: 3.5rem 1.25rem 4.5rem;
  clip-path: polygon(0 0, 100% 0, 100% 88%, 0 100%);
}
header .emoji-row { font-size: 2.2rem; letter-spacing: 0.4rem; }
header h1 { font-size: clamp(2.2rem, 7vw, 3.6rem); margin: 0.4rem 0; text-shadow: 0 3px 0 rgba(0,0,0,0.12); }
header p { font-size: 1.15rem; opacity: 0.95; }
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

.grid { display: grid; gap: 1.2rem; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); }

.card {
  background: var(--card);
  border-radius: var(--radius);
  padding: 1.4rem;
  box-shadow: 0 6px 18px rgba(43,45,66,0.08);
  border-top: 6px solid var(--accent, var(--coral));
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.card:hover { transform: translateY(-4px); box-shadow: 0 10px 24px rgba(43,45,66,0.12); }

.avatar {
  width: 64px; height: 64px; border-radius: 50%;
  display: grid; place-items: center; font-size: 2rem;
  background: var(--accent-soft, #ffe3e3); margin-bottom: 0.8rem;
}
.card h3 { font-size: 1.35rem; }
.label { color: var(--muted); font-size: 0.95rem; }
.pill {
  display: inline-block; font-size: 0.8rem; font-weight: 800; text-transform: uppercase;
  letter-spacing: 0.04em; padding: 0.2rem 0.7rem; border-radius: 999px;
  background: var(--accent-soft, #ffe3e3); color: var(--ink); margin: 0.5rem 0;
}
.pill.away { background: var(--purple); color: #fff; }
.card p { margin-top: 0.5rem; }

.card ul { list-style: none; margin-top: 0.8rem; }
.card li { padding: 0.35rem 0 0.35rem 1.6rem; position: relative; border-bottom: 1px dashed #eee; }
.card li:last-child { border-bottom: none; }
.card li::before { content: "★"; position: absolute; left: 0; color: var(--accent, var(--coral)); }

/* Color themes for each section */
.parents  { --accent: var(--coral);  --accent-soft: #ffe3e3; }
.kids     { --accent: var(--blue);   --accent-soft: #d0ebff; }
.pets     { --accent: var(--teal);   --accent-soft: #c3fae8; }
.vacation { --accent: var(--purple); --accent-soft: #e5dbff; }

/* ---------- Vacation ---------- */
.trip-banner {
  background: linear-gradient(135deg, var(--blue), var(--teal));
  color: #fff; border-radius: var(--radius); padding: 1.6rem; margin-bottom: 1.2rem;
}
.trip-banner h3 { font-size: 1.6rem; }
.trip-banner .when { opacity: 0.9; font-weight: 700; }
.trip-banner p { margin-top: 0.6rem; max-width: 60ch; }
.highlight .icon { font-size: 2rem; }

/* ---------- Photo gallery ---------- */
.gallery-title { font-size: 1.4rem; margin: 2rem 0 1rem; }
.gallery {
  display: grid; gap: 1rem;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
}
.photo {
  background: var(--card); border-radius: var(--radius); overflow: hidden;
  box-shadow: 0 6px 18px rgba(43,45,66,0.08);
}
.photo img {
  display: block; width: 100%; aspect-ratio: 4 / 3;
  object-fit: cover; transition: transform 0.3s ease;
}
.photo:hover img { transform: scale(1.04); }
.photo figcaption {
  padding: 0.7rem 1rem; font-weight: 700;
  border-top: 4px solid var(--accent, var(--purple));
}

/* ---------- Footer ---------- */
footer { text-align: center; padding: 2rem 1rem; color: var(--muted); font-size: 0.95rem; }

/* ---------- Phones ---------- */
@media (max-width: 600px) {
  body { font-size: 16px; }
  header { padding: 2.5rem 1rem 3.5rem; }
  nav a { font-size: 0.85rem; padding: 0.35rem 0.7rem; }
  section > h2 { font-size: 1.55rem; }
  .card { padding: 1.15rem; }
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


def bullet_list(items):
    return "<ul>" + "".join(f"<li>{e(item)}</li>" for item in items) + "</ul>"


def parent_card(parent):
    return f"""
      <article class="card">
        <div class="avatar">{parent['emoji']}</div>
        <h3>{e(parent['name'])}</h3>
        <span class="pill">{e(parent['role'])}</span>
        <p><strong>{e(parent['occupation'])}</strong></p>
        <p class="label">{e(parent['details'])}</p>
      </article>"""


def child_card(child):
    away = " away" if "college" in child["status"].lower() else ""
    return f"""
      <article class="card">
        <div class="avatar">{child['emoji']}</div>
        <h3>{e(child['name'])}, {e(child['age'])}</h3>
        <span class="pill{away}">{e(child['status'])}</span>
        <p class="label">{e(child['school'])}</p>
        {bullet_list(child['activities'])}
      </article>"""


def pet_card(pet):
    return f"""
      <article class="card">
        <div class="avatar">{pet['emoji']}</div>
        <h3>{e(pet['name'])}</h3>
        <span class="pill">{e(pet['kind'])}</span>
        <p class="label">{e(pet['about'])}</p>
      </article>"""


def highlight_card(highlight):
    icon, title, text = highlight
    return f"""
      <article class="card highlight">
        <div class="icon">{icon}</div>
        <h3>{e(title)}</h3>
        <p class="label">{e(text)}</p>
      </article>"""


def photo_card(photo):
    src, caption, alt = photo
    return f"""
      <figure class="photo">
        <img src="{e(src)}" alt="{e(alt)}" loading="lazy">
        <figcaption>{e(caption)}</figcaption>
      </figure>"""


def build_page(family):
    """Put all the pieces together into one full HTML page."""
    trip = family["vacation"]
    member_count = len(family["parents"]) + len(family["children"])

    parents_html = "".join(parent_card(p) for p in family["parents"])
    kids_html = "".join(child_card(c) for c in family["children"])
    pets_html = "".join(pet_card(p) for p in family["pets"])
    trip_html = "".join(highlight_card(h) for h in trip["highlights"])
    photos_html = "".join(photo_card(p) for p in trip.get("photos", []))
    pet_emojis = " ".join(p["emoji"] for p in family["pets"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>The {e(family['last_name'])} Family</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;700&family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
  <style>{CSS}{MENU_CSS}</style>
</head>
<body>{menu_html("family.html")}
  <header>
    <div class="emoji-row">🏡 {pet_emojis}</div>
    <h1>The {e(family['last_name'])} Family</h1>
    <p>{e(family['tagline'])}</p>
    <span class="home">📍 {e(family['hometown'])} · {member_count} of us</span>
  </header>

  <nav>
    <a href="#parents">Parents</a>
    <a href="#kids">Kids</a>
    <a href="#pets">Pets</a>
    <a href="#vacation">Vacation</a>
  </nav>

  <main>
    <section id="parents" class="parents">
      <h2>👪 Meet the Parents</h2>
      <div class="grid">{parents_html}
      </div>
    </section>

    <section id="kids" class="kids">
      <h2>⭐ The Kids</h2>
      <div class="grid">{kids_html}
      </div>
    </section>

    <section id="pets" class="pets">
      <h2>🐾 Our Pets</h2>
      <div class="grid">{pets_html}
      </div>
    </section>

    <section id="vacation" class="vacation">
      <h2>🧳 Our Last Vacation</h2>
      <div class="trip-banner">
        <h3>{e(trip['place'])}</h3>
        <div class="when">{e(trip['when'])}</div>
        <p>{e(trip['summary'])}</p>
      </div>
      <div class="grid">{trip_html}
      </div>

      <h3 class="gallery-title">📸 Vacation Photos</h3>
      <div class="gallery">{photos_html}
      </div>
    </section>
  </main>

  <footer>
    Made with Python and a lot of love by the {e(family['last_name'])} family 💛
  </footer>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# MAIN: build the page and save it to a file
# ---------------------------------------------------------------------------
def main():
    output_file = Path("family.html")
    output_file.write_text(build_page(FAMILY), encoding="utf-8")
    print(f"Done! Created {output_file.resolve()}")


if __name__ == "__main__":
    main()
