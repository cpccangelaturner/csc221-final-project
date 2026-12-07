"""
home_page.py

Builds the home page (index.html) for my CSC 221 final project.
Same setup as the other two pages: the content lives in the HOME dictionary
and the design lives in the CSS and the template functions.

Run it with:  python home_page.py
It creates index.html in the same folder. GitHub Pages opens index.html first.
"""

from html import escape
from pathlib import Path

from site_menu import MENU_CSS, menu_html  # shared menu for all pages

# ---------------------------------------------------------------------------
# CONTENT: everything shown on the home page
# ---------------------------------------------------------------------------
HOME = {
    "title": "Angela's CSC 221 Final Project",
    "welcome": "Welcome! This site is my final project for CSC 221 at "
               "Central Piedmont Community College (CPCC). I used AI and Python "
               "to build two web pages: one for a made-up family and one about me.",

    # Change this to the link for your own repo
    "repo_url": "https://github.com/cpccangelaturner/csc221-final-project",

    # Preview cards: link, preview picture, title, one-line description
    "pages": [
        {"link": "family.html", "image": "images/preview_family.jpg",
         "title": "The Carter Family",
         "text": "Meet a fictional family of five, their pets, and their Outer Banks vacation."},
        {"link": "personal.html", "image": "images/preview_personal.jpg",
         "title": "About Me",
         "text": "My education, my career path into IT, my skills, and my goals."},
    ],

    # How I Built This: one entry per step
    "steps": [
        {"emoji": "💬", "title": "AI prompts",
         "text": "I wrote prompts for Claude (an AI tool) describing what I wanted "
                 "on each page, then asked for changes like adding photos."},
        {"emoji": "🐍", "title": "Python script",
         "text": "Each page has its own Python script. The content is kept in a "
                 "dictionary, and functions turn that data into HTML and CSS."},
        {"emoji": "📄", "title": "Generated HTML",
         "text": "Running a script creates the .html file, so if I change the "
                 "dictionary and run it again, the page updates."},
        {"emoji": "🌐", "title": "GitHub Pages",
         "text": "I uploaded the scripts, HTML files, and images to a public GitHub "
                 "repo and turned on GitHub Pages to put the site online."},
    ],
}

# ---------------------------------------------------------------------------
# DESIGN: the CSS for the page (same style as the other pages)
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
  background: linear-gradient(135deg, var(--coral), var(--orange) 35%, var(--purple) 70%, var(--blue));
  color: #fff;
  text-align: center;
  padding: 3.5rem 1.25rem 4.5rem;
  clip-path: polygon(0 0, 100% 0, 100% 88%, 0 100%);
}
header .badge { display: inline-block; background: rgba(255,255,255,0.25);
  padding: 0.3rem 0.9rem; border-radius: 999px; font-size: 0.95rem; font-weight: 700; }
header h1 { font-size: clamp(2.1rem, 7vw, 3.4rem); margin: 0.6rem 0; text-shadow: 0 3px 0 rgba(0,0,0,0.12); }
header p { font-size: 1.1rem; max-width: 60ch; margin: 0 auto; opacity: 0.97; }

/* ---------- Sections ---------- */
main { max-width: 1000px; margin: 0 auto; padding: 1rem 1.25rem 3rem; }
section { margin-top: 2.6rem; }
section > h2 { font-size: 1.9rem; margin-bottom: 1.2rem; display: flex; align-items: center; gap: 0.6rem; }
section > h2::after { content: ""; flex: 1; height: 4px; border-radius: 4px;
  background: linear-gradient(90deg, var(--accent, var(--coral)), transparent); }

.pages-section { --accent: var(--coral); }
.build-section { --accent: var(--purple); }

/* ---------- Preview cards ---------- */
.previews { display: grid; gap: 1.4rem; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
.preview {
  display: block; text-decoration: none; color: inherit;
  background: var(--card); border-radius: var(--radius); overflow: hidden;
  box-shadow: 0 6px 18px rgba(43,45,66,0.08);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.preview:hover, .preview:focus { transform: translateY(-5px); box-shadow: 0 12px 28px rgba(43,45,66,0.15); }
.preview img {
  display: block; width: 100%; aspect-ratio: 16 / 10; object-fit: cover; object-position: top;
  border-bottom: 5px solid var(--card-color);
}
.preview .body { padding: 1.1rem 1.3rem 1.3rem; }
.preview h3 { font-size: 1.4rem; }
.preview p { color: var(--muted); margin-top: 0.3rem; }
.preview .go { display: inline-block; margin-top: 0.8rem; font-weight: 800; color: var(--card-color); }
.preview:nth-child(1) { --card-color: var(--coral); }
.preview:nth-child(2) { --card-color: var(--purple); }

/* ---------- How I Built This ---------- */
.steps { list-style: none; display: grid; gap: 1.2rem; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); counter-reset: step; }
.step {
  position: relative; background: var(--card); border-radius: var(--radius);
  padding: 1.4rem; box-shadow: 0 6px 18px rgba(43,45,66,0.08);
  border-top: 6px solid var(--step-color);
}
.step::before {
  counter-increment: step; content: counter(step);
  position: absolute; top: 1rem; right: 1rem; width: 30px; height: 30px; border-radius: 50%;
  display: grid; place-items: center; font-weight: 800; font-size: 0.9rem;
  background: var(--step-color); color: #fff;
}
.step .icon { font-size: 2rem; }
.step h3 { font-size: 1.25rem; margin-top: 0.4rem; }
.step p { color: var(--muted); font-size: 0.95rem; margin-top: 0.3rem; }
.step:nth-child(1) { --step-color: var(--coral); }
.step:nth-child(2) { --step-color: var(--orange); }
.step:nth-child(3) { --step-color: var(--teal); }
.step:nth-child(4) { --step-color: var(--blue); }

.repo-link {
  display: inline-flex; align-items: center; gap: 0.5rem; margin-top: 1.5rem;
  background: var(--ink); color: #fff; text-decoration: none; font-weight: 800;
  padding: 0.8rem 1.4rem; border-radius: 999px;
}
.repo-link:hover, .repo-link:focus { background: var(--purple); }

/* ---------- Footer ---------- */
footer { text-align: center; padding: 2rem 1rem; color: var(--muted); font-size: 0.95rem; }

/* ---------- Phones ---------- */
@media (max-width: 600px) {
  body { font-size: 16px; }
  header { padding: 2.5rem 1rem 3.5rem; }
  section > h2 { font-size: 1.55rem; }
  .repo-link { display: flex; justify-content: center; }
}

@media (prefers-reduced-motion: reduce) {
  .preview { transition: none; }
  .preview:hover { transform: none; }
}
"""


# ---------------------------------------------------------------------------
# TEMPLATE FUNCTIONS: turn the dictionary data into HTML pieces
# ---------------------------------------------------------------------------
def e(text):
    """Escape text so special characters like & and < show up correctly."""
    return escape(str(text))


def preview_card(page):
    return f"""
      <a class="preview" href="{e(page['link'])}">
        <img src="{e(page['image'])}" alt="Preview of the {e(page['title'])} page">
        <div class="body">
          <h3>{e(page['title'])}</h3>
          <p>{e(page['text'])}</p>
          <span class="go">Visit page →</span>
        </div>
      </a>"""


def step_card(step):
    return f"""
        <li class="step">
          <div class="icon">{step['emoji']}</div>
          <h3>{e(step['title'])}</h3>
          <p>{e(step['text'])}</p>
        </li>"""


def build_page(home):
    """Put all the pieces together into one full HTML page."""
    previews_html = "".join(preview_card(p) for p in home["pages"])
    steps_html = "".join(step_card(s) for s in home["steps"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{e(home['title'])}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;700&family=Nunito:wght@400;700;800&display=swap" rel="stylesheet">
  <style>{CSS}{MENU_CSS}</style>
</head>
<body>{menu_html("index.html")}
  <header>
    <span class="badge">🎓 CSC 221 · CPCC</span>
    <h1>{e(home['title'])}</h1>
    <p>{e(home['welcome'])}</p>
  </header>

  <main>
    <section class="pages-section">
      <h2>👀 Pick a Page</h2>
      <div class="previews">{previews_html}
      </div>
    </section>

    <section class="build-section">
      <h2>🛠️ How I Built This</h2>
      <ol class="steps">{steps_html}
      </ol>
      <a class="repo-link" href="{e(home['repo_url'])}" target="_blank" rel="noopener">
        💻 See the code on GitHub
      </a>
    </section>
  </main>

  <footer>
    Built with Python by Angela 💜
  </footer>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# MAIN: build the page and save it to a file
# ---------------------------------------------------------------------------
def main():
    output_file = Path("index.html")
    output_file.write_text(build_page(HOME), encoding="utf-8")
    print(f"Done! Created {output_file.resolve()}")


if __name__ == "__main__":
    main()
