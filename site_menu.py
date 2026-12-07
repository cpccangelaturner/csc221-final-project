"""
site_menu.py

The menu bar that goes at the top of every page.
All three scripts (home_page.py, family_page.py, personal_page.py) import
this file, so the menu only has to be changed in one place.
"""

from html import escape

# The pages in the menu: (link, label, emoji)
SITE_PAGES = [
    ("index.html", "Home", "🏠"),
    ("family.html", "Family", "👪"),
    ("personal.html", "About Me", "🙋‍♀️"),
]

SITE_NAME = "Angela's CSC 221 Project"

MENU_CSS = """
/* ---------- Site menu (shared by all pages) ---------- */
.site-menu {
  background: #2b2d42; color: #fff;
  display: flex; align-items: center; justify-content: space-between;
  flex-wrap: wrap; gap: 0.5rem 1rem;
  padding: 0.6rem 1.25rem;
  /* undo the section-menu styles some pages use for "nav" */
  position: static; backdrop-filter: none; border-bottom: none;
}
.site-menu a { background: none; box-shadow: none; }
.site-menu .site-name {
  font-family: "Fredoka", "Nunito", system-ui, sans-serif;
  font-weight: 700; font-size: 1.05rem; color: #fff; text-decoration: none;
}
.site-menu ul { list-style: none; display: flex; flex-wrap: wrap; gap: 0.4rem; }
.site-menu a.page-link {
  display: inline-block; color: #fff; text-decoration: none; font-weight: 700;
  font-size: 0.95rem; padding: 0.4rem 0.9rem; border-radius: 999px;
}
.site-menu a.page-link:hover, .site-menu a.page-link:focus { background: rgba(255,255,255,0.15); }
.site-menu a.page-link[aria-current="page"] { background: #fff; color: #2b2d42; }

@media (max-width: 600px) {
  .site-menu { justify-content: center; padding: 0.6rem 0.5rem; }
  .site-menu .site-name { width: 100%; text-align: center; }
  .site-menu a.page-link { font-size: 0.9rem; padding: 0.35rem 0.75rem; }
}
"""


def menu_html(current_page):
    """Build the menu. current_page is the file name of the page being built,
    so that page's link gets highlighted."""
    links = ""
    for link, label, emoji in SITE_PAGES:
        current = ' aria-current="page"' if link == current_page else ""
        links += (f'<li><a class="page-link" href="{escape(link)}"{current}>'
                  f'{emoji} {escape(label)}</a></li>')
    return f"""
  <nav class="site-menu" aria-label="Site menu">
    <a class="site-name" href="index.html">{escape(SITE_NAME)}</a>
    <ul>{links}</ul>
  </nav>"""
