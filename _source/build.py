"""Build the static site from content.py.

Layout: grey masthead, sticky profile sidebar and a main column, in the
Academic Pages / Minimal Mistakes style.

Usage (from the repository root):  python3 _source/build.py
Writes index.html, publications.html, gallery.html, people.html and cv.html.
Add --preview-unconfirmed to include People entries not yet confirmed (local preview only).
"""
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content import *  # noqa: E402,F401,F403

ROOT = Path(__file__).resolve().parent.parent
SELF = "Munna, M. M. H."
TYPE_LABEL = {"journal": "Journal article", "conference": "Conference paper", "chapter": "Book chapter"}
UPDATED = "December 2026"
PREVIEW = "--preview-unconfirmed" in sys.argv
PEOPLE_LIVE = [p for p in PEOPLE if p.get("confirmed") or PREVIEW]
NAV = [("index.html", "Home"), ("publications.html", "Publications"), ("gallery.html", "Gallery")] \
    + ([("people.html", "People")] if PEOPLE_LIVE else []) + [("cv.html", "CV")]


def e(s):
    return escape(str(s), quote=True)


def authors_html(a):
    return e(a).replace(e(SELF), f"<strong>{e(SELF)}</strong>")


FILTER_JS = """
  <script>
    document.querySelectorAll('[data-filter-group]').forEach(function (bar) {
      var target = document.getElementById(bar.dataset.filterGroup);
      var buttons = bar.querySelectorAll('button');
      buttons.forEach(function (b) {
        b.addEventListener('click', function () {
          var f = b.dataset.filter;
          buttons.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
          target.querySelectorAll('[data-match]').forEach(function (item) {
            item.hidden = !(f === 'all' || item.dataset.match.split('|').indexOf(f) !== -1);
          });
          target.querySelectorAll('[data-group]').forEach(function (g) {
            g.hidden = !g.querySelector('[data-match]:not([hidden])');
          });
        });
      });
    });
  </script>"""


# ---------------------------------------------------------------- shell
def sidebar():
    contact = [f"<li>{e(PERSON['place'])}</li>",
               f'<li><a href="mailto:{e(PERSON["email"])}">{e(PERSON["email"]).replace("@", "<wbr>@")}</a></li>']
    order = ["Google Scholar", "ORCID", "GitHub", "LinkedIn"]
    links = dict(PERSON["links"])
    contact += [f'<li><a href="{e(links[n])}">{e(n)}</a></li>' for n in order if n in links]
    people = ""
    if PEOPLE_LIVE:
        names = "".join(f'<li><a href="people.html">{e(p["name"])}</a></li>' for p in PEOPLE_LIVE)
        people = f'<h3 class="sidebar__heading sidebar__heading--plain">Mentors &amp; collaborators</h3><ul class="sidebar__list">{names}</ul>'
    affs = globals().get("AFFILIATIONS") or [(PERSON["role"].split(", ")[0], PERSON["role"].split(", ", 1)[1])]
    roles = "".join(f'<p class="sidebar__role"><span class="sidebar__title">{e(t)},</span><br>{e(o)}</p>' for t, o in affs)
    return f"""
    <aside class="sidebar" aria-label="Profile">
      <img class="sidebar__photo" src="assets/munna.jpg" alt="Portrait of {e(PERSON['name'])}" width="180" height="180">
      <h2 class="sidebar__name">{e(PERSON['name'])}</h2>
      {roles}
      <h3 class="sidebar__heading">Contact</h3>
      <ul class="sidebar__list">{''.join(contact)}</ul>
      {people}
    </aside>"""


def shell(page, title, desc, main, script=""):
    cur = ' aria-current="page"'
    nav = "".join(f'<li><a href="{h}"{cur if h == page else ""}>{lab}</a></li>' for h, lab in NAV)
    full_title = PERSON["name"] if page == "index.html" else f"{title} | {PERSON['name']}"
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(full_title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta property="og:title" content="{e(full_title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:type" content="profile">
  <meta property="og:image" content="assets/munna-og.jpg">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%230a509e'/%3E%3Ctext x='16' y='22' font-size='17' text-anchor='middle' font-family='Arial' font-weight='700' fill='white'%3EM%3C/text%3E%3C/svg%3E">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="masthead">
    <div class="masthead__inner">
      <p class="masthead__title"><a href="index.html">{e(PERSON['name'])}</a></p>
      <nav aria-label="Main"><ul class="site-nav">{nav}</ul></nav>
    </div>
  </header>
  <div class="page">
{sidebar()}
    <main id="main" class="main">
{main}
    </main>
  </div>
  <footer class="site-footer">
    <p>&copy; 2026 {e(PERSON['name'])}. Layout in the style of <a href="https://academicpages.github.io/">Academic Pages</a> / <a href="https://mmistakes.github.io/minimal-mistakes/">Minimal Mistakes</a>. Last updated {UPDATED}.</p>
  </footer>
{script}
</body>
</html>
"""


# ---------------------------------------------------------------- pieces
def pub_item(p, match=False):
    kind, year, authors, title, venue, doi, status = p
    abbr = VENUE_ABBR.get(doi, TYPE_LABEL[kind])
    badge_text = f"{abbr} ({status.lower()}), {year}" if status else f"{abbr}, {year}"
    m = f' data-match="{kind}"' if match else ""
    return f"""
        <li class="pub"{m}>
          <p class="pub__head"><span class="venue" title="{e(venue)}">{e(badge_text)}</span> <a class="pub__title" href="https://doi.org/{e(doi)}">{e(title)}</a></p>
          <p class="pub__authors">{authors_html(authors)}</p>
          <p class="pub__venue"><em>{e(venue)}</em>. {e(globals().get("PUB_TYPE", {}).get(doi, TYPE_LABEL[kind]))}.</p>
        </li>"""


def filter_bar(target, options, label):
    btns = "".join(
        f'<button type="button" data-filter="{e(k)}" aria-pressed="{str(i == 0).lower()}">{e(lab)} ({n})</button>'
        for i, (k, lab, n) in enumerate(options))
    return f'<div class="filter" role="group" aria-label="{e(label)}" data-filter-group="{target}">{btns}</div>'


def soft(term):
    # lowercase ordinary words, keep acronyms such as IoT, AI, TinyML, LLM
    return " ".join(w if any(c.isupper() for c in w[1:]) else w.lower() for w in term.split())


def gallery_photos():
    return [g for g in GALLERY if (ROOT / "assets" / "gallery" / g["file"]).is_file()]


# ---------------------------------------------------------------- pages
def home():
    by_title = {p[3]: p for p in PUBS}
    selected = "".join(pub_item(by_title[t]) for t in SELECTED if t in by_title)
    terms = [soft(t) for t in INTERESTS]
    interests = ", ".join(terms[:-1]) + ", and " + terms[-1]
    work = "".join(f"<li><strong>{e(t)}:</strong> {e(d)}</li>" for t, d, _ in CURRENT_WORK)
    news = "".join(f'<li><span class="news__date">{e(d)}</span> {e(t)}</li>' for d, t in NEWS)
    service = "".join(f"<li><strong>{e(k)}:</strong> {e(v)}</li>" for k, v in SERVICE)
    photos = gallery_photos()
    gallery = ""
    if photos:
        thumbs = "".join(f"""
          <figure class="thumb"><img src="assets/gallery/{e(g['file'])}" alt="{e(g.get('alt', g['caption']))}" loading="lazy"><figcaption>{e(g['caption'])}</figcaption></figure>"""
                         for g in photos[:3])
        gallery = f"""
      <section class="preview" aria-labelledby="h-gallery">
        <h2 id="h-gallery" class="preview__title"><a href="gallery.html">Gallery</a></h2>
        <div class="thumbs">{thumbs}
        </div>
        <a class="preview__all" href="gallery.html">View the gallery &rarr;</a>
      </section>"""
    main = f"""
      <h1 class="doc-title">About Me</h1>
      <p>{e(ABOUT)}</p>
      <p><strong>Research interests.</strong> My work spans {e(interests)}.</p>
      <p><strong>Current work.</strong> At North South University I am working on:</p>
      <ul class="work">{work}</ul>

      <section class="preview" aria-labelledby="h-news">
        <h2 id="h-news" class="preview__title">News</h2>
        <ul class="news">{news}</ul>
      </section>

      <section class="preview" aria-labelledby="h-pubs">
        <h2 id="h-pubs" class="preview__title"><a href="publications.html">Publications</a></h2>
        <p>{len(PUBS)} peer-reviewed publications across medical imaging, computer vision, agriculture and embedded AI, plus 3 open datasets. Selected work:</p>
        <ul class="pub-list">{selected}
        </ul>
        <a class="preview__all" href="publications.html">View all publications &rarr;</a>
      </section>
{gallery}
      <section class="preview" aria-labelledby="h-service">
        <h2 id="h-service" class="preview__title"><a href="cv.html#service">Services</a></h2>
        <ul class="plain-list">{service}</ul>
        <a class="preview__all" href="cv.html">View full CV &rarr;</a>
      </section>"""
    return shell("index.html", "Home", f"{PERSON['role']}. Research on medical image analysis, computer vision and embedded AI.", main)


def publications():
    counts = {k: sum(1 for p in PUBS if p[0] == k) for k in TYPE_LABEL}
    n_notes = sum(1 for p in PUBS if globals().get("PUB_TYPE", {}).get(p[5]) == "Data Note")
    notes_text = f" (including {n_notes} data notes)" if n_notes else ""
    bar = filter_bar("pub-list", [("all", "All", len(PUBS)), ("journal", "Journals", counts["journal"]),
                                  ("conference", "Conferences", counts["conference"]),
                                  ("chapter", "Book chapter", counts["chapter"])], "Filter publications by type")
    groups = []
    for year in sorted({p[1] for p in PUBS}, reverse=True):
        items = "".join(pub_item(p, match=True) for p in PUBS if p[1] == year)
        groups.append(f'<div data-group><h2 class="year">{year}</h2><ul class="pub-list">{items}\n        </ul></div>')
    datasets = "".join(f"""
        <li class="pub">
          <p class="pub__head"><span class="venue venue--data">Mendeley Data, 2026</span> <a class="pub__title" href="{e(u)}">{e(n)}</a></p>
          <p class="pub__authors">{authors_html(a)}</p>
          <p class="pub__venue">{e(d)}</p>
        </li>""" for n, d, a, u, _ in DATASETS)
    main = f"""
      <h1 class="doc-title">Publications</h1>
      <p class="lead">{len(PUBS)} peer-reviewed publications: {counts['journal']} journal articles{notes_text}, {counts['conference']} conference papers and {counts['chapter']} book chapter. Titles link to the DOI.</p>
      {bar}
      <div id="pub-list">
{''.join(groups)}
      </div>
      <h2 class="year" id="datasets">Datasets</h2>
      <ul class="pub-list">{datasets}
      </ul>"""
    return shell("publications.html", "Publications", f"{len(PUBS)} peer-reviewed publications and 3 datasets by {PERSON['name']}.", main, FILTER_JS)


def gallery():
    photos = gallery_photos()
    for g in GALLERY:
        if g not in photos:
            print("  gallery: waiting for assets/gallery/" + g["file"])
    script = ""
    if photos:
        tags = []
        for g in photos:
            for t in g.get("tags", []):
                if t not in tags:
                    tags.append(t)
        bar = filter_bar("gallery-grid", [("all", "All", len(photos))] +
                         [(t, t, sum(1 for g in photos if t in g.get("tags", []))) for t in tags], "Filter photos by tag")
        items = []
        for g in photos:
            meta = ", ".join(x for x in (g.get("place"), g.get("date")) if x)
            tag_html = "".join(f'<span class="venue">{e(t)}</span>' for t in g.get("tags", []))
            items.append(f"""
        <li class="shot" data-match="{e('|'.join(g.get('tags', [])))}">
          <figure>
            <button type="button" class="shot__open" data-src="assets/gallery/{e(g['file'])}" aria-label="View larger: {e(g['caption'])}">
              <img src="assets/gallery/{e(g['file'])}" alt="{e(g.get('alt', g['caption']))}" loading="lazy">
            </button>
            <figcaption>
              <p class="shot__cap">{e(g['caption'])}</p>
              {f'<p class="shot__meta">{e(meta)}</p>' if meta else ''}
              <p class="shot__tags">{tag_html}</p>
            </figcaption>
          </figure>
        </li>""")
        content = f"""{bar}
      <ul class="gallery" id="gallery-grid">{''.join(items)}
      </ul>
      <dialog class="lightbox" id="lightbox" aria-label="Photo">
        <form method="dialog"><button class="lightbox__close" aria-label="Close">Close</button></form>
        <img alt="">
        <p class="lightbox__cap"></p>
      </dialog>"""
        script = FILTER_JS + """
  <script>
    (function () {
      var dlg = document.getElementById('lightbox');
      if (!dlg || !dlg.showModal) return;
      var img = dlg.querySelector('img'), cap = dlg.querySelector('.lightbox__cap');
      document.querySelectorAll('.shot__open').forEach(function (b) {
        b.addEventListener('click', function () {
          img.src = b.dataset.src;
          img.alt = b.querySelector('img').alt;
          cap.textContent = b.closest('figure').querySelector('.shot__cap').textContent;
          dlg.showModal();
        });
      });
      dlg.addEventListener('click', function (ev) { if (ev.target === dlg) dlg.close(); });
    })();
  </script>"""
    else:
        content = '<p class="empty">Photos from conference presentations, events and awards will be added here.</p>'
    main = f"""
      <h1 class="doc-title">Gallery</h1>
      <p class="lead">Presentations, events and awards.</p>
      {content}"""
    return shell("gallery.html", "Gallery", f"Photos of {PERSON['name']} presenting research and at academic events.", main, script)


def people():
    blocks = []
    for p in PEOPLE_LIVE:
        if p.get("photo") and (ROOT / "assets" / "people" / p["photo"]).is_file():
            pic = f'<img class="person__photo" src="assets/people/{e(p["photo"])}" alt="Portrait of {e(p["name"])}">'
        else:
            initials = "".join(w[0] for w in p["name"].replace("Dr. ", "").split()[:2])
            pic = f'<div class="person__photo person__initials" aria-hidden="true">{e(initials)}</div>'
        name = f'<a href="{e(p["url"])}">{e(p["name"])}</a>' if p.get("url") else e(p["name"])
        lines = "<br>".join(e(l) for l in p.get("lines", []))
        blocks.append(f"""
        <li class="person">
          {pic}
          <div>
            <h2 class="person__name">{name}</h2>
            <p class="person__role">{lines}</p>
            <p>{e(p['bio'])}</p>
          </div>
        </li>""")
    main = f"""
      <h1 class="doc-title">People</h1>
      <p class="lead">Mentors and collaborators I have worked with.</p>
      <ul class="people">{''.join(blocks)}
      </ul>"""
    return shell("people.html", "People", f"Mentors and collaborators of {PERSON['name']}.", main)


def cv():
    def rows(items):
        return "".join(f"""
          <li><span class="cv__date">{e(d)}</span><div><p class="cv__title">{t}</p>{s}</div></li>""" for d, t, s in items)
    edu = rows([(when, e(deg), f'<p class="cv__sub">{e(inst)}. {e(g)}</p>') for inst, deg, when, g in EDUCATION])
    exp = rows([(when, e(role), f'<p class="cv__sub">{e(org)}, {e(loc)}</p>'
                 + (('<ul class="cv__points">' + "".join(f"<li>{e(b)}</li>" for b in bullets) + "</ul>") if bullets else "")) for role, org, loc, when, bullets in EXPERIENCE])
    certs = rows([(d or "", e(n), f'<p class="cv__sub">{e(by)}</p>' if by else "") for n, by, d in CERTS])
    awards = rows([(y, e(t), f'<p class="cv__sub">{e(o)}</p>') for t, o, y in AWARDS])
    lead = rows([(when, e(t), f'<p class="cv__sub">{e(d)}</p>') for t, when, d in LEADERSHIP])
    service = "".join(f"<li><strong>{e(k)}:</strong> {e(v)}</li>" for k, v in SERVICE)
    skills = "".join(f"<li><strong>{e(k)}:</strong> {e(v)}</li>" for k, v in SKILLS)
    credly = dict(PERSON["links"]).get("Credly badges")
    main = f"""
      <h1 class="doc-title">CV</h1>
      <section class="cv" aria-labelledby="education"><h2 id="education">Education</h2><ul class="cv__list">{edu}</ul></section>
      <section class="cv" aria-labelledby="experience"><h2 id="experience">Research &amp; professional experience</h2><ul class="cv__list">{exp}</ul></section>
      <section class="cv" aria-labelledby="certifications"><h2 id="certifications">Certifications</h2><ul class="cv__list">{certs}</ul>
        {f'<p class="cv__note">Verified badges on <a href="{e(credly)}">Credly</a>.</p>' if credly else ''}</section>
      <section class="cv" aria-labelledby="awards"><h2 id="awards">Honors &amp; awards</h2><ul class="cv__list">{awards}</ul></section>
      <section class="cv" aria-labelledby="service"><h2 id="service">Academic service</h2><ul class="plain-list">{service}</ul></section>
      <section class="cv" aria-labelledby="leadership"><h2 id="leadership">Leadership</h2><ul class="cv__list">{lead}</ul></section>
      <section class="cv" aria-labelledby="skills"><h2 id="skills">Technical skills</h2><ul class="plain-list">{skills}</ul></section>"""
    return shell("cv.html", "CV", f"Education, experience, certifications and service of {PERSON['name']}.", main)


if __name__ == "__main__":
    pages = [("index.html", home), ("publications.html", publications), ("gallery.html", gallery), ("cv.html", cv)]
    if PEOPLE_LIVE:
        pages.insert(3, ("people.html", people))
    elif (ROOT / "people.html").exists():
        (ROOT / "people.html").unlink()
        print("removed people.html (no confirmed people yet)")
    for name, fn in pages:
        (ROOT / name).write_text(fn(), encoding="utf-8")
        print("wrote", name)
